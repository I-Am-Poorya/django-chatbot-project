# my_main_project/asgi.py
# این فایل در پوشه اصلی پروژه (هم سطح settings.py) قرار دارد.

import os
from django.core.asgi import get_asgi_application
from channels.routing import ProtocolTypeRouter, URLRouter
from channels.auth import AuthMiddlewareStack
import my_app.routing

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'my_main_project.settings')

application = ProtocolTypeRouter({
    "http": get_asgi_application(),
    "websocket": AuthMiddlewareStack(
        URLRouter(
            my_app.routing.websocket_urlpatterns
        )
    ),
})