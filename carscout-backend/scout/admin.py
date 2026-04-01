from django.contrib import admin
from scout.models import Car, CarImage

# Register your models here.
#admin.site.register(Car)
#admin.site.register(CarImage)
from django.contrib import admin
from .models import Car, CarImage


# -----------------------------
# Inline Images (inside Car)
# -----------------------------
class CarImageInline(admin.TabularInline):
    model = CarImage
    extra = 10


# -----------------------------
# Car Admin
# -----------------------------
@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = (
        'maker',
        'model',
        'year',
        'price',
        'fuel_type',
        'transmission',
        'status',
        'seller',
        'created_at',
    )

    list_filter = (
        'maker',
        'fuel_type',
        'transmission',
        'status',
        'year',
    )

    search_fields = (
        'maker',
        'model',
        'seller__username',
    )

    ordering = ('-created_at',)

    inlines = [CarImageInline]


# -----------------------------
# Car Image Admin (Optional separate view)
# -----------------------------
@admin.register(CarImage)
class CarImageAdmin(admin.ModelAdmin):
    list_display = ('car', 'uploaded_at','is_primary')