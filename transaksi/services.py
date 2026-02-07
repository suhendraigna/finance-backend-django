from transaksi.models import Transaksi
from kategori.models import Kategori
from common.exceptions import DomainException


class TransaksiService:
    
    def buat_transaksi(self, *, pengguna, judul, jumlah, tipe, kategori_id, tanggal, catatan=""):
        if jumlah <= 0:
            raise DomainException("JUMLAH_TIDAK_VALID", "Jumlah harus lebih dari nol.")

        try:
            kategori = Kategori.objects.get(id=kategori_id, pengguna=pengguna)
        except Kategori.DoesNotExist:
            raise DomainException("KATEGORI_TIDAK_DITEMUKAN", "Kategori tidak ditemukan.")

        return Transaksi.objects.create(
            pengguna=pengguna,
            judul=judul,
            jumlah=jumlah,
            tipe=tipe,
            kategori=kategori,
            tanggal=tanggal,
            catatan=catatan,
        )

    def daftar_transaksi(self, *, pengguna):
        return Transaksi.objects.filter(pengguna=pengguna).order_by("-tanggal")

    def ubah_transaksi(self, *, transaksi, judul, jumlah, tipe, kategori_id, tanggal, catatan=""):
        if jumlah <= 0:
            raise DomainException("JUMLAH_TIDAK_VALID", "Jumlah harus lebih dari nol.")

        transaksi.judul = judul
        transaksi.jumlah = jumlah
        transaksi.tipe = tipe
        transaksi.tanggal = tanggal
        transaksi.catatan = catatan

        transaksi.save()
        return transaksi

    def hapus_transaksi(self, *, transaksi):
        transaksi.delete()
