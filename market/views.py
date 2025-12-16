from rest_framework.views import APIView
from rest_framework.response import Response
from binance.client import Client

class MarketPriceView(APIView):
    def get(self, request):
        client = Client()
        btc = client.get_symbol_ticker(symbol="BTCUSDT")
        eth = client.get_symbol_ticker(symbol="ETHUSDT")
        return Response({
            "BTC": btc,
            "ETH": eth
        })
