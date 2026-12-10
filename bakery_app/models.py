from django.db import models


class Order(models.Model):
    """Stores customer cart orders placed on Musafir Cafe & Bakery."""

    items = models.JSONField(default=list)
    fulfillment_mode = models.CharField(max_length=20, default='delivery')
    promo_code = models.CharField(max_length=32, blank=True, default='')
    total_amount = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Order #{self.pk} (${self.total_amount} - {self.fulfillment_mode})'


class CustomCakeRequest(models.Model):
    """Stores custom cake and catering inquiries."""

    name = models.CharField(max_length=120)
    event_date = models.CharField(max_length=40)
    flavor = models.CharField(max_length=100)
    size = models.CharField(max_length=80)
    notes = models.TextField(blank=True, default='')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.name} - {self.flavor} ({self.event_date})'


class CustomerReview(models.Model):
    """Stores customer reviews submitted on the landing page."""

    name = models.CharField(max_length=120)
    city = models.CharField(max_length=120)
    quote = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.name} ({self.city})'


class NewsletterSubscriber(models.Model):
    """Stores email addresses subscribed to the Musafir Cafe & Bakery newsletter."""

    email = models.EmailField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.email
