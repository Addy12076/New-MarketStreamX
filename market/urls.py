from django.urls import path
from .views import MarketPriceView

urlpatterns = [
    path('prices/', MarketPriceView.as_view()),
]
