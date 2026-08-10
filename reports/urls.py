from django.urls import path
from . import views

app_name = 'reports'

urlpatterns = [
    path('item/<int:item_pk>/', views.report_item, name='create'),
    path('moderate/', views.report_list, name='list'),
]
