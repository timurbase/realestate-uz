from django.contrib import admin
from .models import Region, District, PropertyType, PriceData, PredictionResult


@admin.register(Region)
class RegionAdmin(admin.ModelAdmin):
    list_display = ['name', 'avg_price_sqm', 'growth_rate', 'demand_index', 'supply_index']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']


@admin.register(District)
class DistrictAdmin(admin.ModelAdmin):
    list_display = ['name', 'region', 'avg_price_sqm']
    list_filter = ['region']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']


@admin.register(PropertyType)
class PropertyTypeAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'icon']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(PriceData)
class PriceDataAdmin(admin.ModelAdmin):
    list_display = ['region', 'district', 'property_type', 'price_sqm', 'date']
    list_filter = ['region', 'property_type', 'date']
    date_hierarchy = 'date'


@admin.register(PredictionResult)
class PredictionResultAdmin(admin.ModelAdmin):
    list_display = ['region', 'property_type', 'current_price_sqm', 'price_3m', 'price_6m', 'price_12m', 'created_at']
    list_filter = ['region', 'property_type']
    readonly_fields = ['created_at']
