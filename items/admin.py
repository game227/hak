from django.contrib import admin
from .models import Category, SubCategory, Item, ItemImage, ItemRequest, ExchangeRequest, Donation, Review


class ItemImageInline(admin.TabularInline):
    model = ItemImage
    extra = 1


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'order']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(SubCategory)
class SubCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'slug']
    list_filter = ['category']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ['title', 'owner', 'category', 'item_type', 'condition', 'status', 'created_at']
    list_filter = ['item_type', 'condition', 'status', 'category']
    search_fields = ['title', 'description', 'location']
    inlines = [ItemImageInline]


@admin.register(ItemRequest)
class ItemRequestAdmin(admin.ModelAdmin):
    list_display = ['item', 'requester', 'status', 'created_at']
    list_filter = ['status']


@admin.register(ExchangeRequest)
class ExchangeRequestAdmin(admin.ModelAdmin):
    list_display = ['offered_item', 'requested_item', 'sender', 'receiver', 'status', 'created_at']
    list_filter = ['status']


@admin.register(Donation)
class DonationAdmin(admin.ModelAdmin):
    list_display = ['item', 'donor', 'recipient', 'created_at']


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['reviewer', 'reviewed_user', 'rating', 'created_at']
