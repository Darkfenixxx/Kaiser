from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Count, Q
from .models import Detection, Alert
from django.utils import timezone
from datetime import timedelta, datetime, time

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
    # Bolt: Performance Optimization ⚡
    # 1. Use localtime to match DB records properly
    # 2. Use __gte and __lte bounds instead of __date to utilize indexes properly.
    # 3. Combine multiple counts into a single aggregate query per model.
    today = timezone.localtime(timezone.now()).date()
    today_start = timezone.make_aware(datetime.combine(today, time.min))
    today_end = timezone.make_aware(datetime.combine(today, time.max))

    detection_stats = Detection.objects.filter(
        timestamp__gte=today_start,
        timestamp__lte=today_end
    ).aggregate(
        total_detections=Count('id'),
        compliant=Count('id', filter=Q(is_alert=False))
    )
    total_detections = detection_stats['total_detections']
    compliant_detections = detection_stats['compliant']

    alert_stats = Alert.objects.filter(
        timestamp__gte=today_start,
        timestamp__lte=today_end
    ).aggregate(
        total_alerts=Count('id'),
        critical_alerts=Count('id', filter=Q(level='critical'))
    )
    total_alerts = alert_stats['total_alerts']
    critical_alerts = alert_stats['critical_alerts']

    compliance = 0
    if total_detections > 0:
        compliance = round((compliant_detections / total_detections) * 100, 1)

    return Response({
        'total_detections': total_detections,
        'total_alerts': total_alerts,
        'critical_alerts': critical_alerts,
        'compliance_score': compliance,
        'date': today.isoformat(),
    })