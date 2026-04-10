from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Detection, Alert
from django.utils import timezone
from datetime import timedelta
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
    today = timezone.now().replace(hour=0, minute=0, second=0, microsecond=0)
    tomorrow = today + timedelta(days=1)

    # Bolt ⚡: Optimized to use single aggregated queries and range lookups instead of
    # multiple .count() queries with __date. Reduces N+1 queries and allows DB indexes usage.
    detection_stats = Detection.objects.filter(
        timestamp__gte=today,
        timestamp__lt=tomorrow
    ).aggregate(
        total=Count('id'),
        compliant=Count('id', filter=Q(is_alert=False))
    )

    alert_stats = Alert.objects.filter(
        timestamp__gte=today,
        timestamp__lt=tomorrow
    ).aggregate(
        total=Count('id'),
        critical=Count('id', filter=Q(level='critical'))
    )

    total_detections = detection_stats['total'] or 0
    total_alerts = alert_stats['total'] or 0
    critical_alerts = alert_stats['critical'] or 0

    compliance = 0
    if total_detections > 0:
        compliant = detection_stats['compliant'] or 0
        compliance = round((compliant / total_detections) * 100, 1)

    return Response({
        'total_detections': total_detections,
        'total_alerts': total_alerts,
        'critical_alerts': critical_alerts,
        'compliance_score': compliance,
        'date': today.date().isoformat(),
    })