from django.db import models
from assets.models import Asset


class InspectionReport(models.Model):
    """Records a formal inspection of an asset."""

    RESULT_CHOICES = [
        ("pass", "Pass"),
        ("pass_with_observations", "Pass with Observations"),
        ("fail", "Fail"),
        ("pending", "Pending Review"),
    ]

    asset = models.ForeignKey(Asset, on_delete=models.CASCADE, related_name="inspections")
    inspector = models.CharField(max_length=200)
    inspection_date = models.DateField()
    next_inspection_date = models.DateField(null=True, blank=True)
    result = models.CharField(max_length=30, choices=RESULT_CHOICES, default="pending")
    observations = models.TextField(blank=True)
    corrective_actions = models.TextField(blank=True)
    checklist_items = models.JSONField(default=list, blank=True)
    is_certified = models.BooleanField(default=False)
    certificate_number = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Inspection: {self.asset.asset_tag} on {self.inspection_date} — {self.result}"

    class Meta:
        ordering = ["-inspection_date"]
