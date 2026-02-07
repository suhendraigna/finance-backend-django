from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from dashboard.services import DashboardService


class DashboardAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        service = DashboardService()
        data = service.ringkasan(pengguna=request.user)
        return Response(data)
