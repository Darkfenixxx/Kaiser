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
    # Optimize query performance by grouping count operations
    # and using datetime range filters instead of the __date lookup for better indexing
    today_local = timezone.localtime(timezone.now()).date()
    start_of_day = timezone.make_aware(datetime.combine(today_local, time.min))
    end_of_day = start_of_day + timedelta(days=1)

    det_agg = Detection.objects.filter(
        timestamp__gte=start_of_day,
        timestamp__lt=end_of_day
    ).aggregate(
        total=Count('id'),
        compliant=Count('id', filter=Q(is_alert=False))
    )

    alt_agg = Alert.objects.filter(
        timestamp__gte=start_of_day,
        timestamp__lt=end_of_day
    ).aggregate(
        total=Count('id'),
        critical=Count('id', filter=Q(level='critical'))
    )

    total_detections = det_agg['total'] or 0
    total_alerts = alt_agg['total'] or 0
    critical_alerts = alt_agg['critical'] or 0

    compliance = 0
    if total_detections > 0:
        compliance = round(((det_agg['compliant'] or 0) / total_detections) * 100, 1)

    return Response({
        'total_detections': total_detections,
        'total_alerts': total_alerts,
        'critical_alerts': critical_alerts,
        'compliance_score': compliance,
        'date': today_local.isoformat(),
    })