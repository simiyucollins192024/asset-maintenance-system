from django.urls import path
from api.views import (
    AssetListView, AssetDetailView, AssetMaintenanceView,
    AssetInspectionView, MaintenanceListView, OverdueMaintenanceView,
    InspectionListView, DashboardView
)

urlpatterns = [
    path("api/assets/", AssetListView.as_view(), name="asset-list"),
    path("api/assets/<int:asset_id>/", AssetDetailView.as_view(), name="asset-detail"),
    path("api/assets/<int:asset_id>/maintenance/", AssetMaintenanceView.as_view(), name="asset-maintenance"),
    path("api/assets/<int:asset_id>/inspections/", AssetInspectionView.as_view(), name="asset-inspections"),
    path("api/maintenance/", MaintenanceListView.as_view(), name="maintenance-list"),
    path("api/maintenance/overdue/", OverdueMaintenanceView.as_view(), name="overdue-maintenance"),
    path("api/inspections/", InspectionListView.as_view(), name="inspection-list"),
    path("api/dashboard/", DashboardView.as_view(), name="dashboard"),
]
