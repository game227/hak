from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404

from accounts.forms import ProfileEditForm
from items.models import Item, ExchangeRequest, Donation


def profile_view(request, username):
    profile_user = get_object_or_404(User, username=username)
    items = profile_user.items.filter(status=Item.Status.AVAILABLE).prefetch_related('images')
    exchanges = ExchangeRequest.objects.filter(
        Q(sender=profile_user) | Q(receiver=profile_user),
        status=ExchangeRequest.Status.ACCEPTED,
    )
    donations = Donation.objects.filter(donor=profile_user)

    stats = {
        'items': profile_user.items.count(),
        'exchanges': exchanges.count(),
        'donations': donations.count(),
    }

    return render(request, 'accounts/profile.html', {
        'profile_user': profile_user,
        'items': items,
        'stats': stats,
    })


@login_required
def profile_edit(request):
    if request.method == 'POST':
        form = ProfileEditForm(request.POST, request.FILES, instance=request.user.profile, user=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profil yangilandi.')
            return redirect('accounts:profile', username=request.user.username)
    else:
        form = ProfileEditForm(instance=request.user.profile, user=request.user)
    return render(request, 'accounts/profile_edit.html', {'form': form})
