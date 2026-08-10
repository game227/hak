from django.db import models


class RecyclingPoint(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    address = models.CharField(max_length=300)
    latitude = models.DecimalField(max_digits=9, decimal_places=6)
    longitude = models.DecimalField(max_digits=9, decimal_places=6)
    phone = models.CharField(max_length=20, blank=True)
    working_hours = models.CharField(max_length=200, blank=True)
    accepted_materials = models.TextField(help_text='Vergul bilan ajratilgan materiallar')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Qayta ishlash punkti'
        verbose_name_plural = 'Qayta ishlash punktlari'
        ordering = ['name']

    def __str__(self):
        return self.name

    @property
    def materials_list(self):
        return [m.strip() for m in self.accepted_materials.split(',') if m.strip()]
