from django.urls import path
from transaksi.views import TransaksiAPIView, TransaksiDetailAPIView

urlpatterns = [
    path("", TransaksiAPIView.as_view()),
    path("<uuid:transaksi_id>/", TransaksiDetailAPIView.as_view()),
]
