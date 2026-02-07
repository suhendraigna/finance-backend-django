from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from transaksi.serializers import TransaksiBuatSerializer, TransaksiResponseSerializer
from transaksi.services import TransaksiService
from transaksi.models import Transaksi
from common.exceptions import DomainException


class TransaksiAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = TransaksiBuatSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        service = TransaksiService()

        try:
            transaksi = service.buat_transaksi(
                pengguna=request.user,
                judul=serializer.validated_data["judul"],
                jumlah=serializer.validated_data["jumlah"],
                tipe=serializer.validated_data["tipe"],
                kategori_id=serializer.validated_data["kategori_id"],
                tanggal=serializer.validated_data["tanggal"],
                catatan=serializer.validated_data["catatan"]
            )
        except DomainException as e:
            return Response(
                {"error": {"kode": e.kode, "pesan": e.pesan}},
                status=status.HTTP_400_BAD_REQUEST,
            )

        return Response(
            TransaksiResponseSerializer(transaksi).data,
            status=status.HTTP_201_CREATED,
        )

    def get(self, request):
        service = TransaksiService()
        transaksi = service.daftar_transaksi(pengguna=request.user)

        return Response(
            TransaksiResponseSerializer(transaksi, many=True).data
        )


class TransaksiDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def put(self, request, transaksi_id):
        serializer = TransaksiBuatSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        try:
            transaksi = Transaksi.objects.get(
                id=transaksi_id,
                pengguna=request.user,
            )
        except Transaksi.DoesNotExist:
            return Response(
                {"error": {"kode": e.kode, "pesan": e.pesan}},
                status=status.HTTP_404_NOT_FOUND,
            )

        service = TransaksiService()

        try:
            transaksi = service.ubah_transaksi(
                transaksi=transaksi,
                judul=serializer.validated_data["judul"],
                jumlah=serializer.validated_data["jumlah"],
                tipe=serializer.validated_data["tipe"],
                kategori_id=serializer.validated_data["kategori_id"],
                tanggal=serializer.validated_data["tanggal"],
                catatan=serializer.validated_data.get("catatan", ""),
            )
        except DomainException as e:
            return Response(
                {"error": {"kode": e.kode, "pesan": e.pesan}},
                status=status.HTTP_400_BAD_REQUEST,
            )

        return Response(TransaksiResponseSerializer(transaksi).data)

    def delete(self, request, transaksi_id):
        try:
            transaksi = Transaksi.objects.get(
                id=transaksi_id,
                pengguna=request.user
            )
        except Transaksi.DoesNotExist:
            return Response(
                {"error": {"pesan": "Transaksi tidak ditemukan."}},
                status=status.HTTP_404_NOT_FOUND,
            )

        service = TransaksiService()
        service.hapus_transaksi(transaksi=transaksi)

        return Response(status=status.HTTP_204_NO_CONTENT)
