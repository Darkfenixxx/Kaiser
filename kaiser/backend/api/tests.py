from django.test import TestCase
from django.utils import timezone
from .models import Detection, Alert
from rest_framework.test import APIClient

class StatsTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        now = timezone.now()

        # Create some detections
        Detection.objects.create(timestamp=now, is_alert=False)
        Detection.objects.create(timestamp=now, is_alert=True)

        # Create some alerts
        Alert.objects.create(timestamp=now, level='low', detection=Detection.objects.first())
        Alert.objects.create(timestamp=now, level='critical', detection=Detection.objects.first())

    def test_get_stats(self):
        response = self.client.get('/api/stats/')
        self.assertEqual(response.status_code, 200)
        data = response.json()

        self.assertEqual(data['total_detections'], 2)
        self.assertEqual(data['total_alerts'], 2)
        self.assertEqual(data['critical_alerts'], 1)
        self.assertEqual(data['compliance_score'], 50.0)
