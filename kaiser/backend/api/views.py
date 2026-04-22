from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Detection, Alert
from django.utils import timezone
from datetime import timedelta, datetime, time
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
    # Bolt ⚡ Optimization:
    # 1. Using timezone.localtime() instead of timezone.now() to avoid UTC mismatch.
    # 2. Using __gte and __lt instead of __date for better database index utilization.
    # 3. Combining 4 database queries into 2 queries using Count and Q.

    today = timezone.localtime(timezone.now()).date()
    start_of_day = timezone.make_aware(datetime.combine(today, time.min))
    end_of_day = start_of_day + timedelta(days=1)

    # Aggregate Detection stats in 1 query instead of 2
    detection_stats = Detection.objects.filter(
        timestamp__gte=start_of_day,
        timestamp__lt=end_of_day
    ).aggregate(
        total=Count('id'),
        compliant=Count('id', filter=Q(is_alert=False))
    )
    total_detections = detection_stats['total']
    compliant = detection_stats['compliant']

    # Aggregate Alert stats in 1 query instead of 2
    alert_stats = Alert.objects.filter(
        timestamp__gte=start_of_day,
        timestamp__lt=end_of_day
    ).aggregate(
        total=Count('id'),
        critical=Count('id', filter=Q(level='critical'))
    )
    total_alerts = alert_stats['total']
    critical_alerts = alert_stats['critical']

    compliance = 0
    if total_detections > 0:
        compliance = round((compliant / total_detections) * 100, 1)

    return Response({
        'total_detections': total_detections,
        'total_alerts': total_alerts,
        'critical_alerts': critical_alerts,
        'compliance_score': compliance,
        'date': today.isoformat(),
    })