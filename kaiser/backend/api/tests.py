from django.test import TestCase
from django.utils import timezone
from .models import Detection, Alert
from rest_framework.test import APIClient

class StatsEndpointTests(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_get_stats(self):
        # Insert test data
        now = timezone.now()
        Detection.objects.create(is_alert=False)
        Detection.objects.create(is_alert=True)
        Alert.objects.create(detection_id=1, level='critical', message='Test')

        response = self.client.get('/api/stats/')
        self.assertEqual(response.status_code, 200)

        data = response.json()
        self.assertEqual(data['total_detections'], 2)
        self.assertEqual(data['total_alerts'], 1)
        self.assertEqual(data['critical_alerts'], 1)
        self.assertEqual(data['compliance_score'], 50.0)

