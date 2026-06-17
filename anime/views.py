# views.py

import json

from rest_framework.views import APIView
from rest_framework.response import Response

from .models import Anime
from .serializers import AnimeSerializer
from .redis_client import redis_client


class AnimeAPIView(APIView):

    def get(self, request, anime_id):

        cache_key = f"anime:{anime_id}"

        # Check Redis
        cached_data = redis_client.get(cache_key)

        if cached_data:
            return Response({
                "source": "redis",
                "data": json.loads(cached_data)
            })

        # Database Query
        anime = Anime.objects.get(id=anime_id)

        serializer = AnimeSerializer(anime)

        # Save to Redis for 10 minutes
        redis_client.set(
            cache_key,
            json.dumps(serializer.data),
            ex=600
        )

        return Response({
            "source": "database",
            "data": serializer.data
        })

    def post(self, request):
        serializer = AnimeSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        anime = serializer.save()

        rd = redis_client.set(
            f"anime:{anime.id}",
            json.dumps(
                serializer.data
            ),
            ex=600
        )

        if rd:
            return Response(
                {
                    "message":"Successfully Created..",
                    "data":serializer.data
                }
            )


        
    