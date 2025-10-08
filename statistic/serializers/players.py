from rest_framework import serializers

from statistic.models import PlayerGameStats


class ResponseListPlayerGameStatsSerializer(serializers.ModelSerializer):
    class Meta:
        model = PlayerGameStats
        fields = '__all__'

