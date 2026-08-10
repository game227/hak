from django.urls import path
from . import views

app_name = 'items'

urlpatterns = [
    path('', views.item_list, name='list'),
    path('create/', views.item_create, name='create'),
    path('my/', views.my_items, name='my_items'),
    path('requests/', views.my_requests, name='my_requests'),
    path('exchange/', views.exchange_list, name='exchange_list'),
    path('exchange/<int:pk>/', views.exchange_detail, name='exchange_detail'),
    path('exchange/<int:pk>/<str:action>/', views.exchange_respond, name='exchange_respond'),
    path('exchange/create/<int:item_pk>/', views.exchange_create, name='exchange_create'),
    path('donations/', views.donation_list, name='donation_list'),
    path('moderate/', views.moderate_items, name='moderate'),
    path('moderate/<int:pk>/<str:action>/', views.moderate_item_action, name='moderate_action'),
    path('<int:pk>/', views.item_detail, name='detail'),
    path('<int:pk>/request/', views.item_request_create, name='request'),
    path('request/<int:pk>/<str:action>/', views.item_request_respond, name='request_respond'),
]
