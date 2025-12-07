from django.urls import path, include
from . import views
from rest_framework import routers
from .api import PlayerViewSet

router = routers.DefaultRouter()
router.register("players", PlayerViewSet)

urlpatterns = [
    path("", views.player_list, name="player_list"),
    path("add/", views.add_player, name="add_player"),
    path("<int:pk>/", views.player_detail, name="player_detail"),
    path("<int:pk>/edit/", views.edit_player, name="edit_player"),
    path("<int:pk>/delete/", views.delete_player, name="delete_player"),
    path("api/", include(router.urls)),
]
