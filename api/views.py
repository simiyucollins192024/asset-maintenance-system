"""
api/views.py — REST API endpoints for the asset maintenance system

Endpoints:
    GET  /api/assets/                  — list all assets
    GET  /api/assets/<id>/             — asset detail
    GET  /api/assets/<id>/maintenance/ — maintenance history for asset
    GET  /api/assets/<id>/inspections/ — inspection history for asset
    GET  /api/maintenance/             — all maintenance logs
    GET  /api/maintenance/overdue/     — overdue maintenance items
    GET  /api/inspections/             — all inspections
    GET  /api/dashboard/               — summary stats for dashboard
"""

import json
from datetime import date, datetime
from django.http import JsonResponse
from django.views import View
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from assets.models import Asset
from maintenance.models import MaintenanceLog
from inspections.models import InspectionReport


def serialise_asset(asset):
    return {
        "id": asset.id,
        "name": asset.name,
        "asset_tag": asset.asset_tag,
        "asset_type": asset.asset_type,
        "location": asset.location,
        "status": asset.status,
        "manufacturer": asset.manufacturer,
        "model_number": asset.model_number,
        "installation_date": str(asset.installation_date) if asset.installation_date else None,
    }


def serialise_maintenance(log):
    return {
        "id": log.id,
        "asset_tag": log.asset.asset_tag,
        "title": log.title,
        "maintenance_type": log.maintenance_type,
        "priority": log.priority,
        "status": log.status,
        "scheduled_date": str(log.scheduled_date),
        "completed_date": str(log.completed_date) if log.completed_date else None,
        "technician": log.technician,
        "cost": float(log.cost) if log.cost else None,
    }


def serialise_inspection(report):
    return {
        "id": report.id,
        "asset_tag": report.asset.asset_tag,
        "inspector": report.inspector,
        "inspection_date": str(report.inspection_date),
        "next_inspection_date": str(report.next_inspection_date) if report.next_inspection_date else None,
        "result": report.result,
        "is_certified": report.is_certified,
        "certificate_number": report.certificate_number,
    }


class AssetListView(View):
    def get(self, request):
        assets = Asset.objects.all()
        status_filter = request.GET.get("status")
        if status_filter:
            assets = assets.filter(status=status_filter)
        return JsonResponse({"count": assets.count(), "assets": [serialise_asset(a) for a in assets]})


class AssetDetailView(View):
    def get(self, request, asset_id):
        try:
            asset = Asset.objects.get(id=asset_id)
        except Asset.DoesNotExist:
            return JsonResponse({"error": "Asset not found"}, status=404)
        return JsonResponse(serialise_asset(asset))


class AssetMaintenanceView(View):
    def get(self, request, asset_id):
        try:
            asset = Asset.objects.get(id=asset_id)
        except Asset.DoesNotExist:
            return JsonResponse({"error": "Asset not found"}, status=404)
        logs = asset.maintenance_logs.all()
        return JsonResponse({"asset_tag": asset.asset_tag, "logs": [serialise_maintenance(l) for l in logs]})


class AssetInspectionView(View):
    def get(self, request, asset_id):
        try:
            asset = Asset.objects.get(id=asset_id)
        except Asset.DoesNotExist:
            return JsonResponse({"error": "Asset not found"}, status=404)
        reports = asset.inspections.all()
        return JsonResponse({"asset_tag": asset.asset_tag, "inspections": [serialise_inspection(r) for r in reports]})


class MaintenanceListView(View):
    def get(self, request):
        logs = MaintenanceLog.objects.select_related("asset").all()
        return JsonResponse({"count": logs.count(), "logs": [serialise_maintenance(l) for l in logs]})


class OverdueMaintenanceView(View):
    def get(self, request):
        today = date.today()
        overdue = MaintenanceLog.objects.filter(
            scheduled_date__lt=today,
            status__in=["scheduled", "in_progress"]
        ).select_related("asset")
        return JsonResponse({"count": overdue.count(), "overdue": [serialise_maintenance(l) for l in overdue]})


class InspectionListView(View):
    def get(self, request):
        reports = InspectionReport.objects.select_related("asset").all()
        return JsonResponse({"count": reports.count(), "inspections": [serialise_inspection(r) for r in reports]})


class DashboardView(View):
    def get(self, request):
        today = date.today()
        return JsonResponse({
            "total_assets": Asset.objects.count(),
            "active_assets": Asset.objects.filter(status="active").count(),
            "assets_under_maintenance": Asset.objects.filter(status="under_maintenance").count(),
            "total_maintenance_logs": MaintenanceLog.objects.count(),
            "overdue_maintenance": MaintenanceLog.objects.filter(
                scheduled_date__lt=today, status__in=["scheduled", "in_progress"]
            ).count(),
            "total_inspections": InspectionReport.objects.count(),
            "failed_inspections": InspectionReport.objects.filter(result="fail").count(),
        })
