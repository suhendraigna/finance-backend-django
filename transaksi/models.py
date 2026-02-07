import uuid
from django.db import models
from django.conf import settings
from kategori.models import Kategori


class Transaksi(models.Model):
    TIPE_MASUK = "MASUK"
    TIPE_KELUAR = "KELUAR"

    PILIHAN_TIPE = [
        (TIPE_MASUK, "Masuk"),
        (TIPE_KELUAR, "Keluar"),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    pengguna = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    judul = models.CharField(max_length=200)
    jumlah = models.IntegerField()
    tipe = models.CharField(max_length=10, choices=PILIHAN_TIPE)
    kategori = models.ForeignKey(Kategori, on_delete=models.PROTECT)
    tanggal = models.DateTimeField()
    catatan = models.TextField(blank=True)
    dibuat_pada = models.DateTimeField(auto_now_add=True)
    diubah_pada = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "transaksi"

    def __str__(self):
        return self.judul
