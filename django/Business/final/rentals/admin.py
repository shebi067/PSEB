from django.contrib import admin
from .models import Booking, Package, Review, Service


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'price', 'unit', 'is_active', 'order')
    list_filter = ('is_active',)
    list_editable = ('price', 'is_active', 'order')
    search_fields = ('title', 'description')


@admin.register(Package)
class PackageAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'duration', 'is_popular', 'order')
    list_filter = ('is_popular',)
    list_editable = ('price', 'is_popular', 'order')
    search_fields = ('name', 'features')


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('customer_name', 'location', 'rating', 'created_at')
    list_filter = ('rating', 'location')
    search_fields = ('customer_name', 'comment')


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('name', 'phone', 'email', 'selected_package', 'preferred_date', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    list_editable = ('status',)
    search_fields = ('name', 'phone', 'email', 'message')
    readonly_fields = ('created_at',)
    fieldsets = (
        ('Customer Details', {
            'fields': ('name', 'phone', 'email'),
        }),
        ('Booking Request', {
            'fields': ('selected_package', 'preferred_date', 'message'),
        }),
        ('Admin Tracking', {
            'fields': ('status', 'created_at'),
        }),
    )
