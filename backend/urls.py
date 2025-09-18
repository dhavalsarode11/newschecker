from django.contrib import admin
from django.http import JsonResponse
from django.urls import path
from newschecker.views import check_news, list_news

# 👇 Add this small function
def home(request):
    return JsonResponse({"message": "Welcome to News Checker API 🚀"})

urlpatterns = [
    path("", home),                  # root welcome page
    path("admin/", admin.site.urls),
    path("check/", check_news),
    path("news/", list_news),        # new endpoint to list all news
]
