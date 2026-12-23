from django.test import TestCase
from django.urls import reverse
from decimal import Decimal
from .models import Product

class ProductCatalogTests(TestCase):
    def setUp(self):
        Product.objects.create(sku='TEST-001', description='Parabrisas Mazda 3', vehicle='Mazda 3', public_price=Decimal('2499.00'), is_available=True)
        Product.objects.create(sku='TEST-002', description='Medallón Sentra', vehicle='Nissan Sentra', public_price=Decimal('1900.00'), is_available=False)
        Product.objects.create(sku='PRIVATE', description='Artículo oculto', public_price=Decimal('1.00'), is_published=False)

    def test_search_finds_product_by_vehicle(self):
        response = self.client.get(reverse('products_api'), {'q':'Mazda'})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['count'], 1)
        self.assertEqual(response.json()['results'][0]['sku'], 'TEST-001')

    def test_no_results(self):
        response = self.client.get(reverse('products_api'), {'q':'no-existe'})
        self.assertEqual(response.json(), {'count': 0, 'results': []})

    def test_unpublished_product_is_never_exposed(self):
        response = self.client.get(reverse('products_api'))
        skus = [p['sku'] for p in response.json()['results']]
        self.assertNotIn('PRIVATE', skus)

    def test_public_api_only_exposes_allowed_fields(self):
        response = self.client.get(reverse('products_api'), {'q':'Mazda'})
        self.assertEqual(set(response.json()['results'][0]), {'sku', 'description', 'vehicle', 'category', 'public_price', 'is_available'})

    def test_catalog_page_renders(self):
        response = self.client.get(reverse('catalog'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Catálogo de productos')
