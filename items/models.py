from django.contrib.auth.models import User
from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    icon = models.CharField(max_length=50, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name = 'Kategoriya'
        verbose_name_plural = 'Kategoriyalar'
        ordering = ['order', 'name']

    def __str__(self):
        return self.name


class SubCategory(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='subcategories')
    name = models.CharField(max_length=100)
    slug = models.SlugField()

    class Meta:
        verbose_name = 'Subkategoriya'
        verbose_name_plural = 'Subkategoriyalar'
        unique_together = ['category', 'slug']

    def __str__(self):
        return f'{self.category.name} — {self.name}'


class Item(models.Model):
    class Condition(models.TextChoices):
        NEW = 'new', 'Yangi'
        GOOD = 'good', 'Yaxshi'
        AVERAGE = 'average', "O'rtacha"
        NEEDS_REPAIR = 'repair', "Ta'mirlash kerak"

    class ItemType(models.TextChoices):
        FREE = 'free', 'Bepul'
        EXCHANGE = 'exchange', 'Almashish'
        DONATION = 'donation', 'Xayriya'

    class Status(models.TextChoices):
        AVAILABLE = 'available', 'Mavjud'
        RESERVED = 'reserved', 'Band'
        GIVEN = 'given', 'Berilgan'
        EXCHANGED = 'exchanged', 'Almashilgan'
        DONATED = 'donated', 'Xayriya qilingan'
        PENDING = 'pending', 'Moderatsiyada'
        REJECTED = 'rejected', 'Rad etilgan'

    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='items')
    title = models.CharField(max_length=200)
    description = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.PROTECT, related_name='items')
    subcategory = models.ForeignKey(
        SubCategory, on_delete=models.SET_NULL, null=True, blank=True, related_name='items'
    )
    condition = models.CharField(max_length=20, choices=Condition.choices, default=Condition.GOOD)
    item_type = models.CharField(max_length=20, choices=ItemType.choices, default=ItemType.FREE)
    location = models.CharField(max_length=200)
    phone = models.CharField(max_length=20, blank=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Buyum'
        verbose_name_plural = 'Buyumlar'
        ordering = ['-created_at']

    def __str__(self):
        return self.title

    @property
    def primary_image(self):
        return self.images.first()


class ItemImage(models.Model):
    item = models.ForeignKey(Item, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='items/')
    is_primary = models.BooleanField(default=False)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Buyum rasmi'
        verbose_name_plural = 'Buyum rasmlari'

    def __str__(self):
        return f'{self.item.title} — rasm'


class ItemRequest(models.Model):
    class Status(models.TextChoices):
        PENDING = 'pending', 'Kutilmoqda'
        ACCEPTED = 'accepted', 'Qabul qilindi'
        REJECTED = 'rejected', 'Rad etildi'

    item = models.ForeignKey(Item, on_delete=models.CASCADE, related_name='requests')
    requester = models.ForeignKey(User, on_delete=models.CASCADE, related_name='item_requests')
    message = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Buyum so\'rovi'
        verbose_name_plural = 'Buyum so\'rovlari'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.requester.username} → {self.item.title}'


class ExchangeRequest(models.Model):
    class Status(models.TextChoices):
        PENDING = 'pending', 'Kutilmoqda'
        ACCEPTED = 'accepted', 'Qabul qilindi'
        REJECTED = 'rejected', 'Rad etildi'
        CANCELLED = 'cancelled', 'Bekor qilindi'

    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_exchanges')
    receiver = models.ForeignKey(User, on_delete=models.CASCADE, related_name='received_exchanges')
    offered_item = models.ForeignKey(Item, on_delete=models.CASCADE, related_name='offered_in_exchanges')
    requested_item = models.ForeignKey(Item, on_delete=models.CASCADE, related_name='requested_in_exchanges')
    message = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Almashish so\'rovi'
        verbose_name_plural = 'Almashish so\'rovlari'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.offered_item.title} ⇄ {self.requested_item.title}'


class Donation(models.Model):
    item = models.OneToOneField(Item, on_delete=models.CASCADE, related_name='donation')
    donor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='donations')
    recipient = models.ForeignKey(
        User, on_delete=models.SET_NULL, null=True, blank=True, related_name='received_donations'
    )
    message = models.TextField(blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Xayriya'
        verbose_name_plural = 'Xayriyalar'

    def __str__(self):
        return f'Xayriya: {self.item.title}'


class Review(models.Model):
    reviewer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviews_given')
    reviewed_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviews_received')
    item = models.ForeignKey(Item, on_delete=models.CASCADE, related_name='reviews', null=True, blank=True)
    rating = models.PositiveSmallIntegerField(default=5)
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Sharh'
        verbose_name_plural = 'Sharhlar'

    def __str__(self):
        return f'{self.reviewer.username} → {self.reviewed_user.username} ({self.rating})'
