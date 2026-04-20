from django.test import TestCase
from rest_framework import status
from rest_framework.test import APIClient
from .models import Detection, Alert
from django.utils import timezone

class StatsViewTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.now = timezone.now()

        # Create some detections
        Detection.objects.create(timestamp=self.now, is_alert=False)
        Detection.objects.create(timestamp=self.now, is_alert=True)
        Detection.objects.create(timestamp=self.now, is_alert=False)

        # Create some alerts
        d1 = Detection.objects.create(timestamp=self.now, is_alert=True)
        d2 = Detection.objects.create(timestamp=self.now, is_alert=True)

        a1 = Alert.objects.create(level='low', detection=d1)
        a2 = Alert.objects.create(level='critical', detection=d2)

        # Update timestamps since auto_now_add overwrites them on creation
        Detection.objects.update(timestamp=self.now)
        Alert.objects.update(timestamp=self.now)

    def test_get_stats(self):
        response = self.client.get('/api/stats/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

        data = response.json()
        self.assertEqual(data['total_detections'], 5)
        self.assertEqual(data['total_alerts'], 2)
        self.assertEqual(data['critical_alerts'], 1)
        self.assertEqual(data['compliance_score'], 40.0)
