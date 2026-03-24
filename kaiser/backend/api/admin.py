from django.contrib import admin
from .models import Detection, Alert

@admin.register(Detection)
class DetectionAdmin(admin.ModelAdmin):
    list_display = ['id', 'person_id', 'zone', 'risk_score', 'is_alert', 'alert_level', 'timestamp']
    list_filter = ['is_alert', 'alert_level', 'zone']
    search_fields = ['person_id', 'zone']

@admin.register(Alert)
class AlertAdmin(admin.ModelAdmin):
    list_display = ['id', 'level', 'telegram_sent', 'timestamp']
    list_filter = ['level', 'telegram_sent']