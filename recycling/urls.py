from django.urls import path
from . import views

app_name = 'recycling'

urlpatterns = [
    path('', views.map_view, name='map'),
    path('<int:pk>/', views.point_detail, name='detail'),
]
