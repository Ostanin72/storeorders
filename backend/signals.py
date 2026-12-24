# backend/signals.py
import logging
from typing import Type

from django.conf import settings
from django.core.mail import EmailMultiAlternatives
from django.db.models.signals import post_save
from django.dispatch import receiver, Signal
from django_rest_passwordreset.signals import reset_password_token_created

from backend.models import ConfirmEmailToken, User, Order

logger = logging.getLogger(__name__)

new_user_registered = Signal()

new_order = Signal()

@receiver(post_save, sender=User)
def new_user_registered_signal(sender: Type[User], instance: User, created: bool, **kwargs):
    """Отправляем письмо с подтверждением почты новому неактивному пользователю."""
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
def password_reset_token_created(sender, instance, reset_password_token, **kwargs):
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
    отправляем письма при изменении статуса заказа
    """

    user = User.objects.get(id=user_id)
    order = Order.objects.filter(user=user).order_by('-id').first()
    items = order.ordered_items.select_related('product_info').all()
    total_sum = sum(item.quantity * item.product_info.price for item in items)
    msg_user = EmailMultiAlternatives(
        # title:
        f'Ваш заказ № {order.id} сформирован',
        # message:
        f'Здравствуйте, {user.first_name}!\n\n'
        f'Ваш заказ № {order.id} успешно оформлен.\n'
        f'Статус: {order.state}\n'
        f'Сумма: {total_sum} руб.',
        # from:
        settings.EMAIL_HOST_USER,
        # to:
        [user.email]
    )
    try:
        msg_user.send()
    except Exception as e:
        (logger.error(f'Не удалось отправить письмо: {e}'))

    # Собираем всех уникальных владельцев магазинов из товаров заказа
    items = (order.ordered_items.select_related('product_info')
             .prefetch_related('product_info__shop__user')
             .all())
    shop_owner_ids = set()

    for item in items:
        owner = item.product_info.shop.user
        if owner:
            shop_owner_ids.add(owner.id)

    owners = User.objects.filter(id__in=shop_owner_ids)

    # отправляем письмо в магазин
    for owner in owners:
        msg_shop = EmailMultiAlternatives(
            # title:
            f'Новый заказ № {order.id} от {user.email} на Ваши товары.',
            # message:
            f'Пользователь {user.get_full_name()} ({user.email})\n '
                    f'оформил заказ № {order.id}.\n'
                    f'Статус: {order.state}.\n'
                    f'Сумма: {total_sum} руб.',
            # from:
            settings.EMAIL_HOST_USER,
            # to:
            [owner.email]
        )
        try:
            msg_shop.send()
        except Exception as e:(
            logger.error(f'Не удалось отправить письмо: {e}'))
