from django.contrib import admin

from .models import CustomCakeRequest, CustomerReview, NewsletterSubscriber, Order


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'fulfillment_mode', 'promo_code', 'total_amount', 'created_at')
    list_filter = ('fulfillment_mode', 'created_at')


@admin.register(CustomCakeRequest)
class CustomCakeRequestAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'flavor', 'size', 'event_date', 'created_at')
    search_fields = ('name', 'flavor')


@admin.register(CustomerReview)
class CustomerReviewAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'city', 'created_at')
    search_fields = ('name', 'city')


@admin.register(NewsletterSubscriber)
class NewsletterSubscriberAdmin(admin.ModelAdmin):
    list_display = ('id', 'email', 'created_at')
    search_fields = ('email',)
