from django.apps import AppConfig
import threading
import asyncio
import os

class MarketConfig(AppConfig):
    name = "market"

    def ready(self):
        # Prevent multiple starts
        if os.environ.get("BINANCE_STREAM_STARTED") == "true":
            return

        os.environ["BINANCE_STREAM_STARTED"] = "true"

        from .binance_stream import binance_listener, price_broadcaster

        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)

        loop.create_task(binance_listener())
        loop.create_task(price_broadcaster())

        threading.Thread(target=loop.run_forever, daemon=True).start()
