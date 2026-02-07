from django.db import models
from transaksi.models import Transaksi


class DashboardService:

    def ringkasan(self, *, pengguna):
        masuk = Transaksi.objects.filter(
            pengguna=pengguna,
            tipe="MASUK",
        ).aggregate(total=models.Sum("jumlah"))["total"] or 0

        keluar = Transaksi.objects.filter(
            pengguna=pengguna,
            tipe="KELUAR",
        ).aggregate(total=models.Sum("jumlah"))["total"] or 0

        return{
            "total_masuk": masuk,
            "total_keluar": keluar,
            "saldo": masuk - keluar,
        }
