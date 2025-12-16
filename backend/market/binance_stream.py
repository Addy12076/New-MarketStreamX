import asyncio
import json
import websockets
from channels.layers import get_channel_layer
from django.core.cache import cache

BINANCE_WS_URL = "wss://stream.binance.com:9443/ws/btcusdt@trade"
CACHE_KEY = "BTCUSDT_LATEST_PRICE"

async def binance_listener():
    async with websockets.connect(BINANCE_WS_URL) as websocket:
        async for message in websocket:
            data = json.loads(message)
            price = data.get("p")
            if price:
                cache.set(CACHE_KEY, price, timeout=5)

async def price_broadcaster():
    channel_layer = get_channel_layer()

    while True:
        price = cache.get(CACHE_KEY)
        if price:
            await channel_layer.group_send(
                "market_prices",
                {
                    "type": "price_update",
                    "symbol": "BTCUSDT",
                    "price": price,
                }
            )
        await asyncio.sleep(1)
