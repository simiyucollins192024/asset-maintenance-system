from django.db import models


class Asset(models.Model):
    """Represents a physical piece of equipment or infrastructure."""

    ASSET_TYPES = [
        ("sensor", "Sensor"),
        ("pump", "Pump"),
        ("valve", "Valve"),
        ("motor", "Motor"),
        ("weighbridge", "Weighbridge"),
        ("server", "Server"),
        ("camera", "Camera"),
        ("other", "Other"),
    ]

    STATUS_CHOICES = [
        ("active", "Active"),
        ("inactive", "Inactive"),
        ("under_maintenance", "Under Maintenance"),
        ("decommissioned", "Decommissioned"),
    ]

    name = models.CharField(max_length=200)
    asset_tag = models.CharField(max_length=100, unique=True)
    asset_type = models.CharField(max_length=50, choices=ASSET_TYPES)
    location = models.CharField(max_length=200)
    manufacturer = models.CharField(max_length=200, blank=True)
    model_number = models.CharField(max_length=100, blank=True)
    serial_number = models.CharField(max_length=100, blank=True)
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default="active")
    purchase_date = models.DateField(null=True, blank=True)
    installation_date = models.DateField(null=True, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.asset_tag} — {self.name}"

    class Meta:
        ordering = ["asset_tag"]
