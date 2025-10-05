from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('register/', views.register_choice, name='register_choice'),
    path('register/customer/', views.register_customer, name='register_customer'),
    path('register/seller/', views.register_seller, name='register_seller'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('profile/', views.profile, name='profile'),
    path('orders/', views.order_history, name='order_history'),
    path('seller/dashboard/', views.seller_dashboard, name='seller_dashboard'),
    path('seller/profile/edit/', views.seller_profile_edit, name='seller_profile_edit'),
    path('seller/analytics/', views.seller_analytics, name='seller_analytics'),
    path('seller/orders/', views.seller_orders, name='seller_orders'),
    path('seller/orders/<uuid:order_id>/update-status/', views.update_order_status, name='update_order_status'),
]