import uuid
from django.db import models
from django.conf import settings


class Kategori(models.Model):
    TIPE_MASUK = "MASUK"
    TIPE_KELUAR = "KELUAR"

    PILIHAN_TIPE = [
        (TIPE_MASUK, "Masuk"),
        (TIPE_KELUAR, "Keluar"),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    pengguna = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    nama = models.CharField(max_length=100)
    tipe = models.CharField(max_length=10, choices=PILIHAN_TIPE)
    dibuat_pada = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "kategori"

    def __str__(self):
        return self.nama
