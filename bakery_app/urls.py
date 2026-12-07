from django.urls import path

from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('api/orders/', views.api_place_order, name='api_place_order'),
    path('api/custom-cake/', views.api_custom_cake, name='api_custom_cake'),
    path('api/reviews/', views.api_reviews, name='api_reviews'),
    path('api/newsletter/', views.api_newsletter, name='api_newsletter'),
]
