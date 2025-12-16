import os
from django.core.asgi import get_asgi_application
from channels.routing import ProtocolTypeRouter, URLRouter

import market.routing

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "marketstreamx.settings")

application = ProtocolTypeRouter({
    "http": get_asgi_application(),
    "websocket": URLRouter(
        market.routing.websocket_urlpatterns
    ),
})
 