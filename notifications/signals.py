from django.db.models.signals import post_save
from django.dispatch import receiver

from items.models import ItemRequest, ExchangeRequest, Item
from notifications.models import Notification


def create_notification(user, notification_type, title, message, link=''):
    Notification.objects.create(
        user=user,
        notification_type=notification_type,
        title=title,
        message=message,
        link=link,
    )


@receiver(post_save, sender=ItemRequest)
def notify_item_request(sender, instance, created, **kwargs):
    if created:
        create_notification(
            user=instance.item.owner,
            notification_type=Notification.NotificationType.ITEM_REQUEST,
            title='Yangi buyum so\'rovi',
            message=f'{instance.requester.username} "{instance.item.title}" buyumini olishni xohlayapti.',
            link=f'/items/{instance.item.pk}/',
        )


@receiver(post_save, sender=ExchangeRequest)
def notify_exchange_request(sender, instance, created, **kwargs):
    if created:
        create_notification(
            user=instance.receiver,
            notification_type=Notification.NotificationType.EXCHANGE,
            title='Almashish taklifi',
            message=(
                f'{instance.sender.username} "{instance.offered_item.title}" ni '
                f'"{instance.requested_item.title}" ga almashtirishni taklif qildi.'
            ),
            link=f'/exchange/{instance.pk}/',
        )
    elif instance.status == ExchangeRequest.Status.ACCEPTED:
        for user in [instance.sender, instance.receiver]:
            create_notification(
                user=user,
                notification_type=Notification.NotificationType.ACCEPTED,
                title='Almashish qabul qilindi',
                message=f'"{instance.offered_item.title}" ⇄ "{instance.requested_item.title}" almashuvi tasdiqlandi.',
                link=f'/exchange/{instance.pk}/',
            )
    elif instance.status == ExchangeRequest.Status.REJECTED:
        create_notification(
            user=instance.sender,
            notification_type=Notification.NotificationType.REJECTED,
            title='Almashish rad etildi',
            message=f'"{instance.requested_item.title}" uchun almashish taklifingiz rad etildi.',
            link=f'/exchange/{instance.pk}/',
        )

