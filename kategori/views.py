from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from kategori.serializers import KategoriBuatSerializer, KategoriResponseSerializer
from kategori.services import KategoriService
from common.exceptions import DomainException


class KategoriAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = KategoriBuatSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        service = KategoriService()

        try:
            kategori = service.buat_kategori(
                pengguna=request.user,
                nama=serializer.validated_data["nama"],
                tipe=serializer.validated_data["tipe"],
            )
        except DomainException as e:
            return Response(
                {"error": {"kode": e.kode, "pesan": e.pesan}},
                status=status.HTTP_400_BAD_REQUEST,
            )

        return Response(
            KategoriResponseSerializer(kategori).data,
            status=status.HTTP_201_CREATED,
        )

    def get(self, request):
        service = KategoriService()
        kategori = service.daftar_kategori(pengguna=request.user)

        return Response(
            KategoriResponseSerializer(kategori, many=True).data
        )
