from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Detection, Alert
from django.db.models import Count, Q
from django.utils import timezone
from datetime import datetime, time, timedelta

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
    # Use timezone-aware range instead of __date to allow DB index usage
    today = timezone.localtime(timezone.now()).date()
    today_start = timezone.make_aware(datetime.combine(today, time.min))
    tomorrow_start = today_start + timedelta(days=1)

    # Batch counts into single aggregate queries
    detection_stats = Detection.objects.filter(
        timestamp__gte=today_start,
        timestamp__lt=tomorrow_start
    ).aggregate(
        total_detections=Count('id'),
        compliant=Count('id', filter=Q(is_alert=False))
    )

    total_detections = detection_stats['total_detections'] or 0
    compliant_count = detection_stats['compliant'] or 0

    alert_stats = Alert.objects.filter(
        timestamp__gte=today_start,
        timestamp__lt=tomorrow_start
    ).aggregate(
        total_alerts=Count('id'),
        critical_alerts=Count('id', filter=Q(level='critical'))
    )

    total_alerts = alert_stats['total_alerts'] or 0
    critical_alerts = alert_stats['critical_alerts'] or 0

    compliance = 0
    if total_detections > 0:
        compliance = round((compliant_count / total_detections) * 100, 1)

    return Response({
        'total_detections': total_detections,
        'total_alerts': total_alerts,
        'critical_alerts': critical_alerts,
        'compliance_score': compliance,
        'date': today.isoformat(),
    })