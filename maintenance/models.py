from django.db import models
from assets.models import Asset


class MaintenanceLog(models.Model):
    """Records a maintenance activity performed on an asset."""

    MAINTENANCE_TYPES = [
        ("preventive", "Preventive"),
        ("corrective", "Corrective"),
        ("inspection", "Inspection"),
        ("calibration", "Calibration"),
        ("upgrade", "Upgrade"),
    ]

    PRIORITY_CHOICES = [
        ("low", "Low"),
        ("medium", "Medium"),
        ("high", "High"),
        ("critical", "Critical"),
    ]

    STATUS_CHOICES = [
        ("scheduled", "Scheduled"),
        ("in_progress", "In Progress"),
        ("completed", "Completed"),
        ("cancelled", "Cancelled"),
    ]

    asset = models.ForeignKey(Asset, on_delete=models.CASCADE, related_name="maintenance_logs")
    maintenance_type = models.CharField(max_length=50, choices=MAINTENANCE_TYPES)
    title = models.CharField(max_length=200)
    description = models.TextField()
    priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES, default="medium")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="scheduled")
    scheduled_date = models.DateField()
    completed_date = models.DateField(null=True, blank=True)
    technician = models.CharField(max_length=200)
    cost = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    downtime_hours = models.FloatField(null=True, blank=True)
    parts_replaced = models.TextField(blank=True)
    findings = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.asset.asset_tag} — {self.title} ({self.scheduled_date})"

    class Meta:
        ordering = ["-scheduled_date"]
