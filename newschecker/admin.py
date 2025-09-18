from django.contrib import admin
from .models import NewsItem

@admin.register(NewsItem)
class NewsItemAdmin(admin.ModelAdmin):
    list_display = ("text", "verdict", "verified")
    list_filter = ("verdict", "verified")
    search_fields = ("text",)
