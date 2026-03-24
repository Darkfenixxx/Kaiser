from django.contrib import admin
from django.urls import path
from api import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/detections/', views.get_recent_detections),
    path('api/alerts/', views.get_alerts),
    path('api/stats/', views.get_stats),
]