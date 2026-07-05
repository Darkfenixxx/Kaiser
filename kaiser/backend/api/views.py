from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Detection, Alert
from django.utils import timezone
from datetime import datetime, time, timedelta
from django.db.models import Count, Q

@api_view(['GET'])
def get_recent_detections(request):
    last_minute = timezone.now() - timedelta(minutes=1)
    detections = Detection.objects.filter(
        timestamp__gte=last_minute
    )[:50]

    data = [{
        'id': d.id,
        'person_id': d.person_id,
        'zone': d.zone,
        'detected_classes': d.detected_classes,
        'missing_classes': d.missing_classes,
        'risk_score': d.risk_score,
        'alert_level': d.alert_level,
        'is_alert': d.is_alert,
        'timestamp': d.timestamp.isoformat(),
        'snapshot_path': d.snapshot_path,
    } for d in detections]

    return Response(data)


@api_view(['GET'])
def get_alerts(request):
    alerts = Alert.objects.all()[:20]

    data = [{
        'id': a.id,
        'message': a.message,
        'level': a.level,
        'telegram_sent': a.telegram_sent,
        'timestamp': a.timestamp.isoformat(),
        'snapshot_path': a.snapshot_path,
    } for a in alerts]

    return Response(data)


@api_view(['GET'])
def get_stats(request):
    # Optimize: Use timezone-aware boundary instead of __date to use indices
    # and use aggregate to avoid multiple queries
    today_date = timezone.localtime(timezone.now()).date()
    start_of_today = timezone.make_aware(datetime.combine(today_date, time.min))
    start_of_tomorrow = start_of_today + timedelta(days=1)

    # Single query for Detections
    detection_stats = Detection.objects.filter(
        timestamp__gte=start_of_today,
        timestamp__lt=start_of_tomorrow
    ).aggregate(
        total=Count('id'),
        compliant=Count('id', filter=Q(is_alert=False))
    )
    total_detections = detection_stats['total'] or 0
    compliant_detections = detection_stats['compliant'] or 0

    # Single query for Alerts
    alert_stats = Alert.objects.filter(
        timestamp__gte=start_of_today,
        timestamp__lt=start_of_tomorrow
    ).aggregate(
        total=Count('id'),
        critical=Count('id', filter=Q(level='critical'))
    )
    total_alerts = alert_stats['total'] or 0
    critical_alerts = alert_stats['critical'] or 0

    compliance = 0
    if total_detections > 0:
        compliance = round((compliant_detections / total_detections) * 100, 1)

    return Response({
        'total_detections': total_detections,
        'total_alerts': total_alerts,
        'critical_alerts': critical_alerts,
        'compliance_score': compliance,
        'date': today_date.isoformat(),
    })