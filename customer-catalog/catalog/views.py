from django.http import JsonResponse
from django.shortcuts import render
from django.db.models import Q
from .models import Product

def search_products(query):
    products = Product.objects.filter(is_published=True)
    if query:
        products = products.filter(Q(sku__icontains=query) | Q(description__icontains=query) | Q(vehicle__icontains=query))
    return products

def catalog_page(request):
    query = request.GET.get('q', '').strip()[:100]
    products = search_products(query)[:50]
    return render(request, 'catalog/index.html', {'products': products, 'query': query})

def products_api(request):
    query = request.GET.get('q', '').strip()[:100]
    products = search_products(query)[:50]
    result = [{
        'sku': p.sku,
        'description': p.description,
        'vehicle': p.vehicle,
        'category': p.category,
        'public_price': str(p.public_price),
        'is_available': p.is_available,
    } for p in products]
    return JsonResponse({'count': len(result), 'results': result})
