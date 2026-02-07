from rest_framework import serializers
from kategori.models import Kategori


class KategoriBuatSerializer(serializers.Serializer):
    nama = serializers.CharField()
    tipe = serializers.ChoiceField(choices=Kategori.PILIHAN_TIPE)


class KategoriResponseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Kategori
        fields = ["id", "nama", "tipe"]
