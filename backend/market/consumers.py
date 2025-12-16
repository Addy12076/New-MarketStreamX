import json
from channels.generic.websocket import AsyncWebsocketConsumer

class MarketConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        await self.channel_layer.group_add(
            "market_prices",
            self.channel_name
        )
        await self.accept()
        print("✅ WebSocket accepted")

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(
            "market_prices",
            self.channel_name
        )

    async def price_update(self, event):
        await self.send(text_data=json.dumps({
            "symbol": event["symbol"],
            "price": event["price"]
        }))
