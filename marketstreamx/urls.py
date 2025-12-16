from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('accounts.urls')),
    path('api/market/', include('market.urls')),
    path('api/news/', include('news.urls')),
]
