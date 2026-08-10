from django.contrib.auth.models import User
from django.db import models

from items.models import Item


class Report(models.Model):
    class Reason(models.TextChoices):
        SPAM = 'spam', 'Spam'
        FAKE = 'fake', 'Fake item'
        ILLEGAL = 'illegal', 'Noqonuniy kontent'
        INCORRECT = 'incorrect', "Noto'g'ri ma'lumot"
        OTHER = 'other', 'Boshqa'

    class Status(models.TextChoices):
        PENDING = 'pending', 'Kutilmoqda'
        REVIEWED = 'reviewed', "Ko'rib chiqildi"
        RESOLVED = 'resolved', 'Hal qilindi'
        DISMISSED = 'dismissed', 'Rad etildi'

    reporter = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reports_made')
    item = models.ForeignKey(Item, on_delete=models.CASCADE, related_name='reports', null=True, blank=True)
    reported_user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name='reports_received', null=True, blank=True
    )
    reason = models.CharField(max_length=20, choices=Reason.choices)
    description = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    reviewed_by = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, blank=True, related_name='reports_reviewed'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Shikoyat'
        verbose_name_plural = 'Shikoyatlar'
        ordering = ['-created_at']

    def __str__(self):
        target = self.item.title if self.item else self.reported_user.username
        return f'Shikoyat: {target}'
