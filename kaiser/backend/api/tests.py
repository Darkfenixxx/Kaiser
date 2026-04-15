from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from .models import Detection, Alert
from datetime import timedelta

class StatsViewTest(TestCase):
    def setUp(self):
        # Because auto_now_add is set, we need to save the instances and then update the timestamp field manually
        self.now = timezone.now()
        yesterday = self.now - timedelta(days=2)

        # Today's detections
        d1 = Detection.objects.create(is_alert=False)
        d1.timestamp = self.now
        d1.save(update_fields=['timestamp'])

        d2 = Detection.objects.create(is_alert=True)
        d2.timestamp = self.now
        d2.save(update_fields=['timestamp'])

        # Yesterday's detection
        d3 = Detection.objects.create(is_alert=False)
        d3.timestamp = yesterday
        d3.save(update_fields=['timestamp'])

        # Today's alerts
        a1 = Alert.objects.create(detection=d2, level='critical')
        a1.timestamp = self.now
        a1.save(update_fields=['timestamp'])

        a2 = Alert.objects.create(detection=d2, level='warning')
        a2.timestamp = self.now
        a2.save(update_fields=['timestamp'])

        # Yesterday's alert
        a3 = Alert.objects.create(detection=d3, level='critical')
        a3.timestamp = yesterday
        a3.save(update_fields=['timestamp'])

    def test_get_stats(self):
        response = self.client.get('/api/stats/')
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data['total_detections'], 2)
        self.assertEqual(data['total_alerts'], 2)
        self.assertEqual(data['critical_alerts'], 1)
        self.assertEqual(data['compliance_score'], 50.0) # 1 compliant out of 2 total detections
        self.assertEqual(data['date'], timezone.localtime(timezone.now()).date().isoformat())
