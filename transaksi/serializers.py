from rest_framework import serializers
from transaksi.models import Transaksi


class TransaksiBuatSerializer(serializers.Serializer):
    judul = serializers.CharField()
    jumlah = serializers.IntegerField()
    tipe = serializers.ChoiceField(choices=Transaksi.PILIHAN_TIPE)
    kategori_id = serializers.UUIDField()
    tanggal = serializers.DateTimeField()
    catatan = serializers.CharField(required=False, allow_blank=True)


class TransaksiResponseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transaksi
        fields = [
            "id",
            "judul",
            "jumlah",
            "tipe",
            "kategori",
            "tanggal",
            "catatan",
        ]
