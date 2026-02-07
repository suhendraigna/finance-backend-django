from django.urls import path
from dashboard.views import DashboardAPIView


urlpatterns = [
    path("", DashboardAPIView.as_view()),
]
