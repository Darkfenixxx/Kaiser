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
    now = timezone.now()

    # ⚡ Bolt Optimization:
    # 1. Using __gte and __lt instead of __date allows the database to use indexes.
    # 2. Aggregating counts in a single query reduces DB hits from 4 to 2.
    start_of_day = now.replace(hour=0, minute=0, second=0, microsecond=0)
    end_of_day = start_of_day + timedelta(days=1)

    det_stats = Detection.objects.filter(
        timestamp__gte=start_of_day,
        timestamp__lt=end_of_day
    ).aggregate(
        total=Count('id'),
        compliant=Count('id', filter=Q(is_alert=False))
    )

    total_detections = det_stats['total'] or 0
    compliant_detections = det_stats['compliant'] or 0

    alert_stats = Alert.objects.filter(
        timestamp__gte=start_of_day,
        timestamp__lt=end_of_day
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
        'date': now.date().isoformat(),
    })