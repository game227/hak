from django.shortcuts import render, get_object_or_404

from .models import RecyclingPoint


def map_view(request):
    points = RecyclingPoint.objects.filter(is_active=True)
    material_filter = request.GET.get('material', '')
    if material_filter:
        points = points.filter(accepted_materials__icontains=material_filter)

    points_data = [
        {
            'id': p.pk,
            'name': p.name,
            'address': p.address,
            'lat': float(p.latitude),
            'lng': float(p.longitude),
            'phone': p.phone,
            'hours': p.working_hours,
            'materials': p.materials_list,
        }
        for p in points
    ]

    all_materials = set()
    for p in RecyclingPoint.objects.filter(is_active=True):
        all_materials.update(p.materials_list)

    return render(request, 'recycling/map.html', {
        'points': points,
        'points_json': points_data,
        'all_materials': sorted(all_materials),
        'material_filter': material_filter,
    })


def point_detail(request, pk):
    point = get_object_or_404(RecyclingPoint, pk=pk, is_active=True)
    return render(request, 'recycling/detail.html', {'point': point})
