import json
from decimal import Decimal, InvalidOperation

from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.decorators.http import require_http_methods

from .models import CustomCakeRequest, CustomerReview, NewsletterSubscriber, Order


def _parse_json(request):
    try:
        return json.loads(request.body.decode('utf-8') or '{}')
    except (UnicodeDecodeError, json.JSONDecodeError):
        return None


@ensure_csrf_cookie
def home(request):
    """Render the Musafir Cafe & Bakery single-page storefront."""
    return render(request, 'index.html')


@require_http_methods(['POST'])
def api_place_order(request):
    """Persist a cart order in SQLite and return its confirmation ID."""
    data = _parse_json(request)
    if data is None:
        return JsonResponse({'error': 'Invalid JSON payload.'}, status=400)

    items = data.get('items', [])
    if not isinstance(items, list) or len(items) == 0:
        return JsonResponse({'error': 'Cart is empty.'}, status=400)

    try:
        total_amount = Decimal(str(data.get('total_amount', '0')))
    except (InvalidOperation, ValueError):
        return JsonResponse({'error': 'Invalid total amount.'}, status=400)

    order = Order.objects.create(
        items=items,
        fulfillment_mode=str(data.get('fulfillment_mode', 'delivery'))[:20],
        promo_code=str(data.get('promo_code', ''))[:32],
        total_amount=total_amount,
    )
    return JsonResponse({'status': 'ok', 'order_id': order.pk})


@require_http_methods(['POST'])
def api_custom_cake(request):
    """Persist a custom cake inquiry."""
    data = _parse_json(request)
    if data is None:
        return JsonResponse({'error': 'Invalid JSON payload.'}, status=400)

    name = str(data.get('name', '')).strip()
    event_date = str(data.get('event_date', '')).strip()
    if not name or not event_date:
        return JsonResponse({'error': 'Name and event date are required.'}, status=400)

    req = CustomCakeRequest.objects.create(
        name=name[:120],
        event_date=event_date[:40],
        flavor=str(data.get('flavor', ''))[:100],
        size=str(data.get('size', ''))[:80],
        notes=str(data.get('notes', '')).strip(),
    )
    return JsonResponse({'status': 'ok', 'id': req.pk})


@require_http_methods(['GET', 'POST'])
def api_reviews(request):
    """List recent reviews or save a new customer review."""
    if request.method == 'GET':
        reviews = list(
            CustomerReview.objects.order_by('-created_at').values('name', 'city', 'quote')[:6]
        )
        return JsonResponse({'reviews': reviews})

    data = _parse_json(request)
    if data is None:
        return JsonResponse({'error': 'Invalid JSON payload.'}, status=400)

    name = str(data.get('name', '')).strip()
    city = str(data.get('city', '')).strip()
    quote = str(data.get('quote', '')).strip()
    if not name or not city or not quote:
        return JsonResponse({'error': 'Name, city, and review are required.'}, status=400)

    review = CustomerReview.objects.create(name=name[:120], city=city[:120], quote=quote)
    return JsonResponse(
        {
            'status': 'ok',
            'review': {'name': review.name, 'city': review.city, 'quote': review.quote},
        }
    )


@require_http_methods(['POST'])
def api_newsletter(request):
    """Subscribe an email address to the newsletter."""
    data = _parse_json(request)
    if data is None:
        return JsonResponse({'error': 'Invalid JSON payload.'}, status=400)

    email = str(data.get('email', '')).strip().lower()
    if not email or '@' not in email:
        return JsonResponse({'error': 'Valid email is required.'}, status=400)

    _, created = NewsletterSubscriber.objects.get_or_create(email=email)
    return JsonResponse({'status': 'ok', 'created': created})
