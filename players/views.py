from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from .models import Player
from .forms import PlayerForm


def player_list(request):
    q = request.GET.get("q", "")
    team = request.GET.get("team", "")
    role = request.GET.get("role", "")

    players = Player.objects.all()

    # Search by name
    if q:
        players = players.filter(name__icontains=q)

    # Filter by team
    if team:
        players = players.filter(team=team)

    # Filter by batsman / bowler / all-rounder
    if role:
        players = players.filter(role=role)

    paginator = Paginator(players, 10)
    page_obj = paginator.get_page(request.GET.get("page"))

    return render(request, "players/player_list.html", {
        "players": page_obj,
        "q": q,
        "team": team,
        "role": role,
        "teams": Player.TEAM_CHOICES,
        "roles": Player.ROLE_CHOICES,
    })


def player_detail(request, pk):
    player = get_object_or_404(Player, pk=pk)
    return render(request, "players/player_detail.html", {"player": player})


@login_required
def add_player(request):
    if request.method == "POST":
        form = PlayerForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("player_list")
    else:
        form = PlayerForm()

    return render(request, "players/player_form.html", {
        "form": form,
        "title": "Add Player"
    })


@login_required
def edit_player(request, pk):
    player = get_object_or_404(Player, pk=pk)

    if request.method == "POST":
        form = PlayerForm(request.POST, request.FILES, instance=player)
        if form.is_valid():
            form.save()
            return redirect("player_detail", pk=pk)
    else:
        form = PlayerForm(instance=player)

    return render(request, "players/player_form.html", {
        "form": form,
        "title": "Edit Player"
    })


@login_required
def delete_player(request, pk):
    player = get_object_or_404(Player, pk=pk)

    if request.method == "POST":
        player.delete()
        return redirect("player_list")

    return render(request, "players/player_confirm_delete.html", {"player": player})
