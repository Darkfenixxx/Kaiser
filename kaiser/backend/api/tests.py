from django.test import TestCase
from django.utils import timezone
from datetime import timedelta
from api.models import Detection, Alert
from rest_framework.test import APIClient

class StatsTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        now = timezone.now()

        # Create some detections
        d1 = Detection.objects.create(is_alert=False, timestamp=now)
        d2 = Detection.objects.create(is_alert=True, timestamp=now)

        # Create some alerts
        Alert.objects.create(detection=d2, level='low', timestamp=now)
        Alert.objects.create(detection=d2, level='critical', timestamp=now)

    def test_get_stats(self):
        response = self.client.get('/api/stats/')
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data['total_detections'], 2)
        self.assertEqual(data['total_alerts'], 2)
        self.assertEqual(data['critical_alerts'], 1)
        self.assertEqual(data['compliance_score'], 50.0)

