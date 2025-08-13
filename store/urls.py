from django.urls import path
from . import views

urlpatterns = [
    path('order/', views.place_order, name='place_order'),
    path('success/<str:order_id>/', views.order_success, name='order_success'),
    path('contact/', views.contact, name='contact'),
    path('', views.home, name='home'),
    path('orders/', views.order_list, name='order_list'),
    path('orders/<str:order_id>/', views.order_detail, name='order_detail'),
    # ... existing order/contact URLs ...



]