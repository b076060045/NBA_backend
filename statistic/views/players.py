from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.pagination import PageNumberPagination
from drf_spectacular.utils import extend_schema, OpenApiParameter, OpenApiExample
from drf_spectacular.types import OpenApiTypes
from statistic.serializers import ResponseListPlayerGameStatsSerializer

from statistic.models import PlayerGameStats
from nba_backend.utils.responses import NbaBackendException, NbaBackendResponse
from nba_backend.utils.decorators import try_catch_decorator

class StandardResultsSetPagination(PageNumberPagination):
    page_size = 20
    page_size_query_param = 'page_size'
    max_page_size = 100

@extend_schema(tags=['Players'])
class PlayerGameStatsViewSet(viewsets.ViewSet):
    lookup_url_kwarg = 'id' 
    """
    API endpoint that allows player game statistics to be viewed.
    """
    @extend_schema(
        summary="List player game statistics",
        description="Retrieve a list of player game statistics, optionally filtered by game ID.",
        parameters=[
            OpenApiParameter(
                name="gameId",
                type=OpenApiTypes.STR,
                location=OpenApiParameter.QUERY,
                description="Filter by game ID",
                required=False,
                examples=[
                    OpenApiExample(
                        "Example 1",
                        summary="Filter by game ID",
                        value="0022200001"
                    ),
                ],
            ),
        ],
        responses={
            200: OpenApiTypes.OBJECT,
            400: OpenApiTypes.OBJECT,
            500: OpenApiTypes.OBJECT
        }
    )
    @try_catch_decorator
    def list(self, request):
        try:
            return NbaBackendResponse.success(
                message="Success",
                data=ResponseListPlayerGameStatsSerializer(PlayerGameStats.objects.all(), many = True).data
            )
        except Exception as e:
            raise NbaBackendException(
                error=NbaBackendResponse.INVALID_PARAMETER,
                data=None,
                message=str(e),
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
        
    @extend_schema(
        summary="Retrieve a player game statistics by ID",
        description="Retrieve a player game statistics by ID.",
        parameters=[
            OpenApiParameter(
                name="id",
                type=OpenApiTypes.INT,
                location=OpenApiParameter.PATH,
                description="Player game statistics ID",
                required=True,
                examples=[
                    OpenApiExample(
                        "Example 1",
                        summary="Retrieve player game statistics by ID",
                        value=1
                    ),
                ],
            ),
        ],
        responses={
            200: OpenApiTypes.OBJECT,
            400: OpenApiTypes.OBJECT,
            500: OpenApiTypes.OBJECT
        }
    )
    @try_catch_decorator
    def retrieve(self, request, id):
        try:
            print(PlayerGameStats.objects.get(id=int(id)))
            return NbaBackendResponse.success(
                message="Success",
                data=ResponseListPlayerGameStatsSerializer(PlayerGameStats.objects.get(id=id)).data
            )
        except Exception as e:
            raise NbaBackendException(
                error=NbaBackendResponse.INVALID_PARAMETER,
                data=None,
                message=str(e),
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

    @action(detail=False, methods=['get'], url_path='(?P<player_id>[^/.]+)/team_id/(?P<team_id>[^/.]+)', name='player-game-stats-detail')
    def player_game_stats_detail(self, request, player_id, team_id):
        try:
            return NbaBackendResponse.success(
                message="Success",
                data=ResponseListPlayerGameStatsSerializer(PlayerGameStats.objects.get(personId=player_id, teamId=team_id)).data
            )
        except Exception as e:
            raise NbaBackendException(
                error=NbaBackendResponse.INVALID_PARAMETER,
                data=None,
                message=str(e),
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
            )