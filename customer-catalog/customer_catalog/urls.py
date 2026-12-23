from django.contrib import admin
from django.urls import path
from catalog import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.catalog_page, name='catalog'),
    path('api/products/', views.products_api, name='products_api'),
]
