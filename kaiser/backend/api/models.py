from django.db import models

class Detection(models.Model):
    # ⚡ BOLT OPTIMIZATION: Added db_index=True to speed up time-based filtering and ordering
    # Impact: O(log N) lookups instead of O(N) table scans for timestamp__gte and timestamp__date queries
    timestamp = models.DateTimeField(auto_now_add=True, db_index=True)
    zone = models.CharField(max_length=100, default='Zona Principal')
    person_id = models.IntegerField(default=0)
    detected_classes = models.JSONField(default=list)
    missing_classes = models.JSONField(default=list)
    risk_score = models.FloatField(default=0.0)
    snapshot_path = models.CharField(max_length=500, blank=True, null=True)
    is_alert = models.BooleanField(default=False)
    alert_level = models.CharField(
        max_length=20,
        choices=[
            ('low', 'Baja'),
            ('medium', 'Media'),
            ('critical', 'Crítica')
        ],
        default='low'
    )

    class Meta:
        ordering = ['-timestamp']

    def __str__(self):
        return f"Detection {self.id} - Person {self.person_id} - {self.timestamp}"


class Alert(models.Model):
    detection = models.ForeignKey(Detection, on_delete=models.CASCADE, related_name='alerts')
    # ⚡ BOLT OPTIMIZATION: Added db_index=True to speed up time-based filtering and ordering
    # Impact: O(log N) lookups instead of O(N) table scans for timestamp__date queries
    timestamp = models.DateTimeField(auto_now_add=True, db_index=True)
    message = models.TextField()
    level = models.CharField(
        max_length=20,
        choices=[
            ('low', 'Baja'),
            ('medium', 'Media'),
            ('critical', 'Crítica')
        ],
        default='low'
    )
    telegram_sent = models.BooleanField(default=False)
    snapshot_path = models.CharField(max_length=500, blank=True, null=True)

    class Meta:
        ordering = ['-timestamp']

    def __str__(self):
        return f"Alert {self.id} - {self.level} - {self.timestamp}"