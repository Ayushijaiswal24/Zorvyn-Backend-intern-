from django.contrib import admin
from .models import Transaction


@admin.register(Transaction)
class TransactionAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "amount", "type", "category", "date", "created_at")
    list_filter = ("type", "category", "date")
    search_fields = ("notes", "category", "user__email")
    ordering = ("-date",)
