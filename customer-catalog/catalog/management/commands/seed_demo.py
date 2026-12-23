from django.core.management.base import BaseCommand
from catalog.models import Product

DEMO = [
    ('FW-DEMO-101', 'Parabrisas Mazda 3', 'Mazda 3 · 2004–2009', 'Parabrisas', '2450.00', True),
    ('FW-DEMO-102', 'Parabrisas Nissan Frontier', 'Nissan Frontier · 2021–2026', 'Parabrisas', '2850.00', True),
    ('FW-DEMO-103', 'Parabrisas Chevrolet Aveo', 'Chevrolet Aveo · 2018–2023', 'Parabrisas', '2290.00', False),
    ('DW-DEMO-104', 'Medallón Volkswagen Jetta', 'Volkswagen Jetta · 2011–2018', 'Medallón', '1980.00', True),
    ('FD-DEMO-105', 'Cristal lateral Toyota Corolla', 'Toyota Corolla · 2014–2019', 'Lateral', '1390.00', False),
    ('FW-DEMO-106', 'Parabrisas Honda Civic', 'Honda Civic · 2016–2021', 'Parabrisas', '3120.00', True),
]
class Command(BaseCommand):
    help = 'Crea seis productos completamente ficticios para demostración local.'
    def handle(self, *args, **kwargs):
        for sku, description, vehicle, category, price, available in DEMO:
            Product.objects.update_or_create(sku=sku, defaults={
                'description': description, 'vehicle': vehicle, 'category': category,
                'public_price': price, 'is_available': available, 'is_published': True,
            })
        self.stdout.write(self.style.SUCCESS('6 productos ficticios cargados.'))
