from kategori.models import Kategori
from common.exceptions import DomainException


class KategoriService:

    def buat_kategori(self, *, pengguna, nama, tipe):
        if not nama:
            raise DomainException("NAMA_KATEGORI_KOSONG", "Nama kategori wajib disini")

        return Kategori.objects.create(
            pengguna=pengguna,
            nama=nama,
            tipe=tipe,
        )

    def daftar_kategori(self, *, pengguna):
        return Kategori.objects.filter(pengguna=pengguna)
