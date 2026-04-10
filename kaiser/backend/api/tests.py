from django.test import TestCase, Client
from django.utils import timezone
from datetime import timedelta
from django.urls import reverse
from .models import Detection, Alert

class StatsViewTests(TestCase):
    def setUp(self):
        self.client = Client()

        now = timezone.now()
        yesterday = now - timedelta(days=1)

        # Today's detections
        # Compliant
        for _ in range(5):
            d = Detection.objects.create(is_alert=False)
            d.timestamp = now
            d.save()

        # Non-compliant (Alert)
        for i in range(3):
            d = Detection.objects.create(is_alert=True)
            d.timestamp = now
            d.save()
            a = Alert.objects.create(
                detection=d,
                level='critical' if i < 2 else 'low'
            )
            a.timestamp = now
            a.save()

        # Yesterday's detections
        for _ in range(4):
            d = Detection.objects.create(is_alert=False)
            d.timestamp = yesterday
            d.save()

        for _ in range(2):
            d = Detection.objects.create(is_alert=True)
            d.timestamp = yesterday
            d.save()
            a = Alert.objects.create(
                detection=d,
                level='critical'
            )
            a.timestamp = yesterday
            a.save()

        # Total today: 8 detections, 3 alerts (2 critical, 1 low)
        # Compliant today: 5
        # Compliance score: 5 / 8 = 62.5%

    def test_get_stats(self):
        # We don't use reverse because urls.py might not be using names
        response = self.client.get('/api/stats/')
        self.assertEqual(response.status_code, 200)

        data = response.json()

        self.assertEqual(data['total_detections'], 8)
        self.assertEqual(data['total_alerts'], 3)
        self.assertEqual(data['critical_alerts'], 2)
        self.assertEqual(data['compliance_score'], 62.5)
        self.assertEqual(data['date'], timezone.now().date().isoformat())
