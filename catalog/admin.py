
from django.contrib import admin
from django.utils.html import format_html

from .models import (
    Category,
    Product,
    RecordDetails,
    TurntableDetails,
    AccessoryDetails,
    AudioEquipmentDetails,
    Review,
)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    search_fields = ('name',)


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        'image_preview',
        'name',
        'category',
        'price',
        'stock',
        'is_active',
    )

    list_filter = ('category', 'is_active')
    search_fields = ('name', 'description')
    prepopulated_fields = {'slug': ('name',)}

    @admin.display(description='Фото')
    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="65" height="65" '
                'style="object-fit: cover; border-radius: 6px;" />',
                obj.image.url
            )
        return 'Нет фото'


@admin.register(RecordDetails)
class RecordDetailsAdmin(admin.ModelAdmin):
    list_display = (
        'album_title',
        'artist',
        'genre',
        'release_year',
        'format',
    )
    search_fields = ('album_title', 'artist',)


@admin.register(TurntableDetails)
class TurntableDetailsAdmin(admin.ModelAdmin):
    list_display = ('brand', 'product', 'drive_type',)
    search_fields = ('brand', 'product__name',)


@admin.register(AccessoryDetails)
class AccessoryDetailsAdmin(admin.ModelAdmin):
    list_display = ('accessory_type', 'product',)


@admin.register(AudioEquipmentDetails)
class AudioEquipmentDetailsAdmin(admin.ModelAdmin):
    list_display = ('brand', 'equipment_type', 'product',)


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = (
        'product',
        'user',
        'rating',
        'created_at',
        'is_published',
    )
    list_filter = ('rating', 'is_published')
    search_fields = ('product__name', 'user__username')
