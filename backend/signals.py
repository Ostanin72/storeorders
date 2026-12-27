# backend/signals.py
import logging

from django.conf import settings
from django.core.mail import EmailMultiAlternatives
from django.db.models.signals import post_save
from django.dispatch import receiver, Signal
from django_rest_passwordreset.signals import reset_password_token_created
from rest_framework.reverse import reverse

from backend.models import ConfirmEmailToken, User, Order, STATE_CHOICES

logger = logging.getLogger(__name__)

new_user_registered = Signal()

new_order = Signal()

order_confirmed_by_partner = Signal()

order_status_changed = Signal()


@receiver(post_save, sender=User)
def new_user_registered_signal(instance: User, created: bool, **kwargs):
    """
    Отправляем письмо с подтверждением почты
     новому неактивному пользователю.
     """
    if not (created and not instance.is_active):
        return

    token, _ = ConfirmEmailToken.objects.get_or_create(user_id=instance.pk)

    msg_user = EmailMultiAlternatives(
        # title:
        f"Password Reset Token for {instance.email}",
        # message:
        token.key,
        # from:
        settings.EMAIL_HOST_USER,
        # to:
        [instance.email]
    )
    try:
        msg_user.send()
    except Exception as e:
        (logger.error(f'Не удалось отправить письмо: {e}'))


@receiver(reset_password_token_created)
def password_reset_token_created(reset_password_token, **kwargs):
    """
    Отправляем письмо с токеном для сброса пароля
    When a token is created, an e-mail needs to be sent to the user
    :param sender: View Class that sent the signal
    :param instance: View Instance that sent the signal
    :param reset_password_token: Token Model Object
    :param kwargs:
    :return:
    """
    # Формирует и отравляет e-mail пользователю
    msg_user = EmailMultiAlternatives(
        # title:
        f'Токен для сброса пароля для {reset_password_token.user}',
        # message:
        f'Токен для сброса пароля: {reset_password_token.key}',
        # from:
        settings.EMAIL_HOST_USER,
        # to:
        [reset_password_token.user.email]
    )
    try:
        msg_user.send()
    except Exception as e:
        (logger.error(f'Не удалось отправить письмо: {e}'))


@receiver(new_order)
def new_order_signal(user_id, **kwargs):
    """
    отправляем письма при изменении статуса нового заказа
    """
    user = User.objects.get(id=user_id)
    order = Order.objects.filter(user=user).order_by('-id').first()

    # Получаем позиции заказа со всей цепочкой за один запрос
    items_qs = order.ordered_items.select_related(
        'product_info__product',
        'product_info__shop'
    ).all()

    # Формируем текстовый список товаров для письма
    order_lines = []
    for item in items_qs:
        product_name = item.product_info.product.name
        shop_name = item.product_info.shop.name
        quantity = item.quantity
        price = item.product_info.price
        line_total = quantity * price

        order_lines.append(
            f'- {product_name} (магазин: {shop_name}) — '
            f'{quantity} шт. × {price:.2f} руб. = {line_total:.2f} руб.'
        )

    items_list_text = '\n'.join(order_lines)\
        if order_lines else '- нет позиций'
    total_sum = sum(
        item.quantity * item.product_info.price for item in items_qs
    )

    msg_user = EmailMultiAlternatives(
        subject=f'Ваш заказ № {order.id} сформирован',
        body=(
            f'Здравствуйте, {user.last_name} '
            f'{user.first_name} {user.middle_name}!\n\n'
            f'Ваш заказ № {order.id} успешно оформлен.\n'
            f'Статус: {order.state}\n\n'
            f'Состав заказа:\n'
            f'{items_list_text}\n\n'
            f'Общая сумма: {total_sum:.2f} руб.'
        ),
        from_email=settings.EMAIL_HOST_USER,
        to=[user.email]
    )

    try:
        msg_user.send()
    except Exception as e:
        logger.error(f'Не удалось отправить письмо пользователю: {e}')

    # Собираем всех уникальных владельцев магазинов из товаров заказа
    items = (order.ordered_items.select_related('product_info')
             .prefetch_related('product_info__shop__user')
             .all())
    shop_owner_ids = set()

    for item in items:
        owner = item.product_info.shop.user
        if owner:
            shop_owner_ids.add(owner.id)

    # Отправляем письмо в магазин
    # Группируем товары по магазинам
    shop_items = {}
    for item in items_qs:
        shop = item.product_info.shop
        if shop.id not in shop_items:
            shop_items[shop.id] = {
                'shop': shop,
                'items': []
            }
        shop_items[shop.id]['items'].append(item)

    # Отправляем письмо каждому владельцу магазина отдельно
    for shop_data in shop_items.values():
        shop = shop_data['shop']
        owner = shop.user

        if not owner or not owner.email:
            continue

        # Формируем список товаров именно этого магазина
        shop_order_lines = []
        shop_total = 0
        for item in shop_data['items']:
            product_name = item.product_info.product.name
            quantity = item.quantity
            price = item.product_info.price
            line_total = quantity * price
            shop_total += line_total

            shop_order_lines.append(
                f'- {product_name} — '
                f'{quantity} шт. × {price:.2f} руб. = {line_total:.2f} руб.'
            )
        confirm_url = (f"{settings.SITE_URL}"
                       f"{reverse(
                           'backend:partner-orders-confirm',
                           kwargs={'pk': order.id}
                       )}/")

        items_list_text = '\n'.join(shop_order_lines)\
            if shop_order_lines else '- нет позиций'

        msg_shop = EmailMultiAlternatives(
            subject=f'Новый заказ № {order.id} от {user.email}',
            body=(
                f'Здравствуйте!\n\n'
                f'Пользователь {user.get_full_name()}'
                f' {user.middle_name} ({user.email}) '
                f'оформил заказ № {order.id}.\n'
                f'Статус заказа: {order.state}.\n\n'
                f'Заказанные у вас товары:\n'
                f'{items_list_text}\n\n'
                f'Сумма по вашему магазину: {shop_total:.2f} руб.\n\n'
                f'Чтобы подтвердить получение заказа, перейдите по ссылке:\n'
                f'{confirm_url}\n\n'
                f'С уважением,\nВаш сервис.'
            ),
            from_email=settings.EMAIL_HOST_USER,
            to=[owner.email]
        )

        try:
            msg_shop.send()
        except Exception as e:
            logger.error(f'Не удалось отправить письмо'
                         f' владельцу магазина {shop.name}: {e}')


@receiver(order_confirmed_by_partner)
def notify_user_on_order_confirmed(sender, order, user, **kwargs):
    """
     Отправляем письмо пользователю,
      когда статус заказа меняется на 'confirmed'.
    """

    msg_user = EmailMultiAlternatives(
        subject=f'Ваш заказ № {order.id} подтверждён',
        body=(
            f'Здравствуйте, {user.get_full_name()}'
            f' {user.middle_name} ({user.email})!\n\n'
            f'Ваш заказ № {order.id} успешно подтверждён всеми поставщиками.\n'
            f'Статус заказа: {order.state}.\n\n'
            'Мы готовим ваш заказ к отправке. Спасибо за покупку!'
        ),
        from_email=settings.EMAIL_HOST_USER,
        to=[order.user.email]
    )
    try:
        msg_user.send()

    except Exception as e:
        logger.error(f'Не удалось отправить письмо'
                     f' о подтверждении заказа {order.id}: {e}')


@receiver(order_status_changed)
def send_order_status_email(sender, order, old_state, new_state, **kwargs):
    """
    Отправляет письмо клиенту при любом изменении статуса заказа.
    """
    # Не отправляем письма для промежуточных действий
    # или если статус не изменился
    if old_state == new_state:
        return

    try:
        subject = f'Обновление статуса заказа № {order.id}'
        status_titles = dict(STATE_CHOICES)
        message = (
            f'Здравствуйте, {order.user.get_full_name()}!\n\n'
            f'Статус вашего заказа № {order.id} изменён.\n\n'
            f'Предыдущий статус: {status_titles.get(old_state, old_state)}\n'
            f'Новый статус: {status_titles.get(new_state, new_state)}\n\n'
        )

        if new_state == 'canceled':
            message += ('К сожалению, ваш заказ был отменён.'
                        ' Приносим извинения за неудобства.')
        elif new_state == 'delivered':
            message += 'Ваш заказ доставлен! Спасибо, что выбрали нас.'
        elif new_state == 'sent':
            message += 'Ваш заказ отправлен. Ожидайте доставку!'
        elif new_state == 'assembled':
            message += 'Ваш заказ собран и готовится к отправке.'
        else:
            message += 'Вы можете отслеживать статус заказа в личном кабинете.'

        msg = EmailMultiAlternatives(
            subject=subject,
            body=message,
            from_email=settings.EMAIL_HOST_USER,
            to=[order.user.email]
        )
        msg.send(fail_silently=True)

    except Exception as e:
        logger.error(f'Не удалось отправить письмо'
                     f' о смене статуса заказа {order.id}: {e}')
