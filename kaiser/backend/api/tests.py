from django.test import TestCase
from django.utils import timezone
from datetime import timedelta
from rest_framework.test import APIRequestFactory
from .models import Detection, Alert
from .views import get_stats

class StatsViewTests(TestCase):
    def setUp(self):
        self.now = timezone.now()

        # We need to manually set the timestamp since it's auto_now_add
        d1 = Detection.objects.create(
            person_id=1, zone="A", detected_classes=["helmet"],
            missing_classes=[], risk_score=0, alert_level="none",
            is_alert=False
        )
        d1.timestamp = self.now
        d1.save()

        d2 = Detection.objects.create(
            person_id=2, zone="B", detected_classes=["helmet"],
            missing_classes=["vest"], risk_score=50, alert_level="warning",
            is_alert=True
        )
        d2.timestamp = self.now
        d2.save()

        # Create some alerts today
        a1 = Alert.objects.create(
            detection=d2, message="Test critical", level="critical",
            telegram_sent=False
        )
        a1.timestamp = self.now
        a1.save()

        a2 = Alert.objects.create(
            detection=d2, message="Test warning", level="warning",
            telegram_sent=False
        )
        a2.timestamp = self.now
        a2.save()

        # Create detections/alerts yesterday
        yesterday = self.now - timedelta(days=2)
        d3 = Detection.objects.create(
            person_id=3, zone="C", detected_classes=["helmet"],
            missing_classes=[], risk_score=0, alert_level="none",
            is_alert=False
        )
        # Using objects.filter().update() to bypass auto_now_add
        Detection.objects.filter(id=d3.id).update(timestamp=yesterday)

        a3 = Alert.objects.create(
            detection=d3, message="Test old critical", level="critical",
            telegram_sent=False
        )
        Alert.objects.filter(id=a3.id).update(timestamp=yesterday)

    def test_get_stats_returns_correct_data(self):
        factory = APIRequestFactory()
        request = factory.get('/api/stats/')
        response = get_stats(request)
        self.assertEqual(response.status_code, 200)

        data = response.data
        self.assertEqual(data['total_detections'], 2)
        self.assertEqual(data['total_alerts'], 2)
        self.assertEqual(data['critical_alerts'], 1)
        self.assertEqual(data['compliance_score'], 50.0) # 1 out of 2 detections is compliant

