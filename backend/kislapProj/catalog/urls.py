from django.urls import path

from . import views

urlpatterns = [
    path("get-fonts/", views.GetFonts.as_view(), name="get-fonts"),
    path("dashboard/", views.Dashboard.as_view(), name="dashboard"),
    path("save-bundle/", views.SaveBundle.as_view(), name="save-bundle"),
    path("font-file/", views.FontFile.as_view(), name="font-file"),
    path("bundle-file/", views.BundleFile.as_view(), name="bundle-file"),
]
