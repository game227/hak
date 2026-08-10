from django.contrib.auth.models import User
from django.db import models


class Notification(models.Model):
    class NotificationType(models.TextChoices):
        ITEM_REQUEST = 'item_request', 'Buyum so\'rovi'
        EXCHANGE = 'exchange', 'Almashish taklifi'
        ACCEPTED = 'accepted', 'Qabul qilindi'
        REJECTED = 'rejected', 'Rad etildi'
        MODERATION = 'moderation', 'Moderatsiya'
        REMOVED = 'removed', 'O\'chirildi'
        SYSTEM = 'system', 'Tizim'

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    notification_type = models.CharField(max_length=20, choices=NotificationType.choices)
    title = models.CharField(max_length=200)
    message = models.TextField()
    link = models.CharField(max_length=300, blank=True)
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Bildirishnoma'
        verbose_name_plural = 'Bildirishnomalar'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.user.username}: {self.title}'
