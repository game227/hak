from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone

from notifications.models import Notification
from .models import Item, ItemRequest, ExchangeRequest, Donation, Category, SubCategory
from .forms import (
    ItemForm, ItemImageFormSet, ItemSearchForm,
    ItemRequestForm, ExchangeRequestForm,
)


def item_list(request):
    form = ItemSearchForm(request.GET or None)
    items = Item.objects.filter(status=Item.Status.AVAILABLE).select_related(
        'category', 'subcategory', 'owner'
    ).prefetch_related('images')

    q = request.GET.get('q', '')
    category = request.GET.get('category', '')
    subcategory = request.GET.get('subcategory', '')
    condition = request.GET.get('condition', '')
    item_type = request.GET.get('item_type', '')
    location = request.GET.get('location', '')

    if q:
        items = items.filter(
            Q(title__icontains=q) | Q(description__icontains=q) | Q(location__icontains=q)
        )
    if category:
        items = items.filter(category__slug=category)
    if subcategory:
        items = items.filter(subcategory__slug=subcategory)
    if condition:
        items = items.filter(condition=condition)
    if item_type:
        items = items.filter(item_type=item_type)
    if location:
        items = items.filter(location__icontains=location)

    paginator = Paginator(items, 12)
    page = request.GET.get('page')
    items_page = paginator.get_page(page)

    categories = Category.objects.prefetch_related('subcategories').all()

    return render(request, 'items/list.html', {
        'items': items_page,
        'form': form,
        'categories': categories,
        'filters': {
            'q': q, 'category': category, 'subcategory': subcategory,
            'condition': condition, 'item_type': item_type, 'location': location,
        },
    })


def item_detail(request, pk):
    item = get_object_or_404(
        Item.objects.select_related('category', 'subcategory', 'owner').prefetch_related('images'),
        pk=pk,
    )
    request_form = ItemRequestForm()
    can_request = (
        request.user.is_authenticated
        and request.user != item.owner
        and item.status == Item.Status.AVAILABLE
    )
    user_items = []
    if request.user.is_authenticated and item.item_type == Item.ItemType.EXCHANGE:
        user_items = Item.objects.filter(
            owner=request.user, status=Item.Status.AVAILABLE, item_type=Item.ItemType.EXCHANGE
        ).exclude(pk=pk)

    return render(request, 'items/detail.html', {
        'item': item,
        'request_form': request_form,
        'can_request': can_request,
        'user_items': user_items,
    })


@login_required
def item_create(request):
    if request.method == 'POST':
        form = ItemForm(request.POST)
        formset = ItemImageFormSet(request.POST, request.FILES)
        if form.is_valid() and formset.is_valid():
            item = form.save(commit=False)
            item.owner = request.user
            item.save()
            formset.instance = item
            formset.save()
            if item.item_type == Item.ItemType.DONATION:
                Donation.objects.create(item=item, donor=request.user)
            messages.success(request, 'Buyum muvaffaqiyatli joylashtirildi! Moderatsiyadan o\'tadi.')
            return redirect('items:detail', pk=item.pk)
    else:
        item_type = request.GET.get('type', '')
        form = ItemForm(initial={'item_type': item_type} if item_type else None)
        formset = ItemImageFormSet()

    return render(request, 'items/create.html', {'form': form, 'formset': formset})


@login_required
def item_request_create(request, pk):
    item = get_object_or_404(Item, pk=pk)
    if request.user == item.owner:
        messages.error(request, 'O\'z buyumingizni so\'ray olmaysiz.')
        return redirect('items:detail', pk=pk)

    if request.method == 'POST':
        form = ItemRequestForm(request.POST)
        if form.is_valid():
            req = form.save(commit=False)
            req.item = item
            req.requester = request.user
            req.save()
            messages.success(request, 'So\'rovingiz yuborildi!')
            return redirect('items:detail', pk=pk)

    return redirect('items:detail', pk=pk)


@login_required
def item_request_respond(request, pk, action):
    req = get_object_or_404(ItemRequest, pk=pk, item__owner=request.user)
    if action == 'accept':
        req.status = ItemRequest.Status.ACCEPTED
        req.item.status = Item.Status.GIVEN if req.item.item_type == Item.ItemType.FREE else Item.Status.RESERVED
        req.item.save()
        Notification.objects.create(
            user=req.requester,
            notification_type=Notification.NotificationType.ACCEPTED,
            title='So\'rov qabul qilindi',
            message=f'"{req.item.title}" buyumini olish so\'rovingiz qabul qilindi.',
            link=f'/items/{req.item.pk}/',
        )
        messages.success(request, 'So\'rov qabul qilindi.')
    elif action == 'reject':
        req.status = ItemRequest.Status.REJECTED
        Notification.objects.create(
            user=req.requester,
            notification_type=Notification.NotificationType.REJECTED,
            title='So\'rov rad etildi',
            message=f'"{req.item.title}" buyumini olish so\'rovingiz rad etildi.',
            link=f'/items/{req.item.pk}/',
        )
        messages.info(request, 'So\'rov rad etildi.')
    req.save()
    return redirect('items:my_requests')


@login_required
def my_items(request):
    items = request.user.items.all().prefetch_related('images')
    return render(request, 'items/my_items.html', {'items': items})


@login_required
def my_requests(request):
    incoming = ItemRequest.objects.filter(item__owner=request.user).select_related('item', 'requester')
    outgoing = request.user.item_requests.select_related('item')
    return render(request, 'items/my_requests.html', {
        'incoming': incoming,
        'outgoing': outgoing,
    })


def exchange_list(request):
    items = Item.objects.filter(
        status=Item.Status.AVAILABLE, item_type=Item.ItemType.EXCHANGE
    ).select_related('category', 'owner').prefetch_related('images')
    return render(request, 'items/exchange_list.html', {'items': items})


@login_required
def exchange_create(request, item_pk):
    requested_item = get_object_or_404(Item, pk=item_pk, item_type=Item.ItemType.EXCHANGE)
    if request.method == 'POST':
        form = ExchangeRequestForm(request.POST)
        form.fields['offered_item'].queryset = Item.objects.filter(
            owner=request.user, status=Item.Status.AVAILABLE, item_type=Item.ItemType.EXCHANGE
        )
        if form.is_valid():
            exchange = form.save(commit=False)
            exchange.sender = request.user
            exchange.receiver = requested_item.owner
            exchange.requested_item = requested_item
            exchange.save()
            messages.success(request, 'Almashish taklifi yuborildi!')
            return redirect('items:exchange_detail', pk=exchange.pk)
    else:
        form = ExchangeRequestForm()
        form.fields['offered_item'].queryset = Item.objects.filter(
            owner=request.user, status=Item.Status.AVAILABLE, item_type=Item.ItemType.EXCHANGE
        )

    return render(request, 'items/exchange_create.html', {
        'form': form,
        'requested_item': requested_item,
    })


@login_required
def exchange_detail(request, pk):
    exchange = get_object_or_404(
        ExchangeRequest.objects.select_related('offered_item', 'requested_item', 'sender', 'receiver'),
        pk=pk,
    )
    return render(request, 'items/exchange_detail.html', {'exchange': exchange})


@login_required
def exchange_respond(request, pk, action):
    exchange = get_object_or_404(ExchangeRequest, pk=pk, receiver=request.user)
    if action == 'accept':
        exchange.status = ExchangeRequest.Status.ACCEPTED
        exchange.offered_item.status = Item.Status.EXCHANGED
        exchange.requested_item.status = Item.Status.EXCHANGED
        exchange.offered_item.save()
        exchange.requested_item.save()
        messages.success(request, 'Almashish qabul qilindi!')
    elif action == 'reject':
        exchange.status = ExchangeRequest.Status.REJECTED
        messages.info(request, 'Almashish rad etildi.')
    exchange.save()
    return redirect('items:exchange_detail', pk=pk)


def donation_list(request):
    items = Item.objects.filter(
        status=Item.Status.AVAILABLE, item_type=Item.ItemType.DONATION
    ).select_related('category', 'owner').prefetch_related('images')
    return render(request, 'items/donation_list.html', {'items': items})


@login_required
def moderate_items(request):
    if not (request.user.is_staff or getattr(request.user.profile, 'is_moderator', False)):
        messages.error(request, 'Ruxsat yo\'q.')
        return redirect('core:home')

    pending = Item.objects.filter(status=Item.Status.PENDING).select_related('owner', 'category')
    return render(request, 'items/moderate.html', {'pending_items': pending})


@login_required
def moderate_item_action(request, pk, action):
    if not (request.user.is_staff or getattr(request.user.profile, 'is_moderator', False)):
        return redirect('core:home')

    item = get_object_or_404(Item, pk=pk)
    if action == 'approve':
        item.status = Item.Status.AVAILABLE
        Notification.objects.create(
            user=item.owner,
            notification_type=Notification.NotificationType.MODERATION,
            title='E\'lon tasdiqlandi',
            message=f'"{item.title}" e\'loningiz moderatsiyadan o\'tdi.',
            link=f'/items/{item.pk}/',
        )
        messages.success(request, 'E\'lon tasdiqlandi.')
    elif action == 'reject':
        item.status = Item.Status.REJECTED
        Notification.objects.create(
            user=item.owner,
            notification_type=Notification.NotificationType.REMOVED,
            title='E\'lon rad etildi',
            message=f'"{item.title}" e\'loningiz moderatsiya qoidalariga mos kelmadi.',
            link=f'/items/{item.pk}/',
        )
        messages.warning(request, 'E\'lon rad etildi.')
    item.save()
    return redirect('items:moderate')
