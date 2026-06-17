from django.urls import path
from .views import AnimeAPIView

urlpatterns = [
    path('animes/<int:anime_id>/', AnimeAPIView.as_view(), name='anime-detail'),
    path('create-anime/', AnimeAPIView.as_view())
]