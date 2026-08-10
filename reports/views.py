from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404

from items.models import Item
from .forms import ReportForm
from .models import Report


@login_required
def report_item(request, item_pk):
    item = get_object_or_404(Item, pk=item_pk)
    if request.method == 'POST':
        form = ReportForm(request.POST)
        if form.is_valid():
            report = form.save(commit=False)
            report.reporter = request.user
            report.item = item
            report.save()
            messages.success(request, 'Shikoyatingiz yuborildi. Moderatorlar ko\'rib chiqadi.')
            return redirect('items:detail', pk=item_pk)
    else:
        form = ReportForm()
    return render(request, 'reports/create.html', {'form': form, 'item': item})


@login_required
def report_list(request):
    if not (request.user.is_staff or getattr(request.user.profile, 'is_moderator', False)):
        messages.error(request, 'Ruxsat yo\'q.')
        return redirect('core:home')

    reports = Report.objects.filter(status=Report.Status.PENDING).select_related('reporter', 'item')
    return render(request, 'reports/list.html', {'reports': reports})
