
from django.contrib import admin
from .models import Book


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'subject', 'condition', 'transaction_type', 'status')
    list_filter = ('condition', 'transaction_type', 'status')
    search_fields = ('title', 'author', 'subject')
