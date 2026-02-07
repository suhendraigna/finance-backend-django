from django.urls import path
from kategori.views import KategoriAPIView

urlpatterns = [
    path("", KategoriAPIView.as_view())
]
