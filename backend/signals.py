# backend/signals.py
import logging
from typing import Type

from django.conf import settings
from django.core.mail import EmailMultiAlternatives
from django.db.models.signals import post_save
from django.dispatch import receiver, Signal
from django_rest_passwordreset.signals import reset_password_token_created

from backend.models import ConfirmEmailToken, User

logger = logging.getLogger(__name__)

new_user_registered = Signal()

new_order = Signal()

@receiver(post_save, sender=User)
def new_user_registered_signal(sender: Type[User], instance: User, created: bool, **kwargs):
    """Отправляем письмо с подтверждением почты новому неактивному пользователю."""
    if not (created and not instance.is_active):
        return

    token, _ = ConfirmEmailToken.objects.get_or_create(user_id=instance.pk)

    msg = EmailMultiAlternatives(
        # title:
        f"Password Reset Token for {instance.email}",
        # message:
        token.key,
        # from:
        settings.EMAIL_HOST_USER,
        # to:
        [instance.email]
    )
    msg.send()


