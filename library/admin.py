from django.contrib import admin
from .models import Book, Publisher

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'published_date', 'publisher']
    list_filter = ['author', 'published_date', 'publisher']
    search_fields = ['title', 'author']

@admin.register(Publisher)
class PublisherAdmin(admin.ModelAdmin):
    list_display = ['name', 'address']
    search_fields = ['name']