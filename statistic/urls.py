from django.urls import path
from statistic.views.players import PlayerGameStatsViewSet
from rest_framework.routers import DefaultRouter
from django.urls import include

router = DefaultRouter()
router.register(r'players', PlayerGameStatsViewSet, basename='players')

urlpatterns = [
    path('/api/', include(router.urls)),
]