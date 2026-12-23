from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal

class Product(models.Model):
    sku = models.CharField(max_length=40, unique=True)
    description = models.CharField(max_length=220)
    vehicle = models.CharField(max_length=160, blank=True)
    category = models.CharField(max_length=60, default='Parabrisas')
    public_price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal('0'))])
    is_available = models.BooleanField(default=False)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ['description', 'sku']

    def __str__(self):
        return f'{self.sku} — {self.description}'
