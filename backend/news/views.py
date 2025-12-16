from rest_framework.views import APIView
from rest_framework.response import Response

class NewsView(APIView):
    def get(self, request):
        return Response([
            {"title": "Markets rise", "source": "Demo"},
            {"title": "BTC hits new high", "source": "Demo"},
        ])
