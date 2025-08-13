from django.contrib import admin
from .models import Order

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('order_id', 'user_name', 'email', 'total_amount', 'created_at')
    readonly_fields = ('order_id', 'created_at')