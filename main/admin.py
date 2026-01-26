from django.contrib import admin
from django.utils.html import format_html

from .models import *


class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'image_preview')

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="width: 80px; height: auto; border-radius: 4px;" />',
                obj.image.url
            )
        return "—"


class SubCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'image_preview')

    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" style="width: 80px; height: auto; border-radius: 4px;" />',
                obj.image.url
            )
        return "—"


class MediaInline(admin.StackedInline):
    model = Media
    extra = 1


class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'details', 'price', 'brand', 'sub_category', 'seller', 'created_at')
    inlines = [MediaInline]


admin.site.register(Category, CategoryAdmin)
admin.site.register(SubCategory, SubCategoryAdmin)
admin.site.register(Product, ProductAdmin)
admin.site.register(Brand)
