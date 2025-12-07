from django.db import models

class Player(models.Model):

    ROLE_CHOICES = [
        ("BAT", "Batsman"),
        ("BOWL", "Bowler"),
        ("AR", "All-rounder"),
        ("WK", "Wicket Keeper"),
    ]

    TEAM_CHOICES = [
        ("CSK", "Chennai Super Kings"),
        ("MI", "Mumbai Indians"),
        ("RCB", "Royal Challengers Bangalore"),
        ("KKR", "Kolkata Knight Riders"),
        ("SRH", "Sunrisers Hyderabad"),
        ("GT", "Gujarat Titans"),
        ("DC", "Delhi Capitals"),
        ("PBKS", "Punjab Kings"),
    ]

    name = models.CharField(max_length=100)
    city = models.CharField(max_length=100, blank=True)
    team = models.CharField(max_length=20, choices=TEAM_CHOICES)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)
    photo = models.ImageField(upload_to="players/")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
