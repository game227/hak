from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Count
from django.shortcuts import render, redirect, get_object_or_404

from accounts.forms import RegisterForm
from items.models import Item, ExchangeRequest, Donation, Category
from recycling.models import RecyclingPoint


def home(request):
    recent_items = Item.objects.filter(status=Item.Status.AVAILABLE).select_related(
        'category', 'owner'
    ).prefetch_related('images')[:8]

    stats = {
        'total_items': Item.objects.filter(status__in=[
            Item.Status.AVAILABLE, Item.Status.GIVEN, Item.Status.EXCHANGED, Item.Status.DONATED
        ]).count(),
        'exchanges': ExchangeRequest.objects.filter(status=ExchangeRequest.Status.ACCEPTED).count(),
        'donations': Donation.objects.count(),
        'reused': Item.objects.filter(status__in=[
            Item.Status.GIVEN, Item.Status.EXCHANGED, Item.Status.DONATED
        ]).count(),
        'recycling_points': RecyclingPoint.objects.filter(is_active=True).count(),
        'total_users': User.objects.count(),
    }

    categories = Category.objects.annotate(item_count=Count('items')).order_by('order')[:6]
    recycling_preview = RecyclingPoint.objects.filter(is_active=True)[:3]

    return render(request, 'core/home.html', {
        'recent_items': recent_items,
        'stats': stats,
        'categories': categories,
        'recycling_preview': recycling_preview,
    })


def register_view(request):
    if request.user.is_authenticated:
        return redirect('core:home')
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Eco Tashkent\'ga xush kelibsiz!')
            return redirect('core:home')
    else:
        form = RegisterForm()
    return render(request, 'accounts/register.html', {'form': form})


@login_required
def dashboard_view(request):
    if not (request.user.is_staff or getattr(request.user.profile, 'is_moderator', False)):
        messages.error(request, 'Sizda bu sahifaga kirish huquqi yo\'q.')
        return redirect('core:home')

    stats = {
        'total_users': User.objects.count(),
        'total_items': Item.objects.count(),
        'free_items': Item.objects.filter(item_type=Item.ItemType.FREE, status=Item.Status.AVAILABLE).count(),
        'exchanged_items': Item.objects.filter(status=Item.Status.EXCHANGED).count(),
        'donated_items': Item.objects.filter(status=Item.Status.DONATED).count(),
        'recycling_points': RecyclingPoint.objects.filter(is_active=True).count(),
        'active_users': User.objects.filter(items__isnull=False).distinct().count(),
        'pending_items': Item.objects.filter(status=Item.Status.PENDING).count(),
        'pending_reports': __import__('reports.models', fromlist=['Report']).Report.objects.filter(
            status='pending'
        ).count(),
    }

    return render(request, 'core/dashboard.html', {'stats': stats})


@login_required
def notifications_view(request):
    notifications = request.user.notifications.all()[:50]
    request.user.notifications.filter(is_read=False).update(is_read=True)
    return render(request, 'notifications/list.html', {'notifications': notifications})
