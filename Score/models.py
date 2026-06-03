from django.db import models

class Team(models.Model):
    name = models.CharField(max_length=100)
    short_name = models.CharField(max_length=10, unique=True)
    captain = models.CharField(max_length=100)
    coach = models.CharField(max_length=100, default="Head Coach")
    
    boundary_percentage = models.FloatField(default=18.4)
    win_rate_last_5 = models.CharField(max_length=20, default="W,W,L,W,W")
    projected_finish_rank = models.IntegerField(default=2)
    playoff_probability = models.IntegerField(default=92)
    momentum_index = models.FloatField(default=14.2)

    def __str__(self):
        return self.short_name

class Player(models.Model):
    ROLE_CHOICES = [
        ('BAT', 'Batsman'),
        ('BOWL', 'Bowler'),
        ('AR', 'All-Rounder'),
        ('WK', 'Wicket-Keeper')
    ]
    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='players')
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=4, choices=ROLE_CHOICES)
    mvp_rating = models.FloatField(default=8.5)
    
    strike_rate = models.FloatField(default=140.0)
    average = models.FloatField(default=35.0)
    highest_score = models.IntegerField(default=100)

    def __str__(self):
        return f"{self.name} ({self.team.short_name})"

class Match(models.Model):
    STATUS_CHOICES = [('UP', 'Upcoming'), ('LIVE', 'Live'), ('COMP', 'Completed')]
    team_a = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='matches_a')
    team_b = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='matches_b')
    venue = models.CharField(max_length=150, default="Eden Gardens, Kolkata")
    status = models.CharField(max_length=4, choices=STATUS_CHOICES, default='UP')
    toss_details = models.CharField(max_length=200, blank=True)
    target = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.team_a.short_name} vs {self.team_b.short_name} - {self.status}"

class LiveScoreboard(models.Model):
    match = models.OneToOneField(Match, on_delete=models.CASCADE, related_name='live_score')
    runs = models.IntegerField(default=0)
    wickets = models.IntegerField(default=0)
    overs = models.FloatField(default=0.0)
    required_run_rate = models.FloatField(default=6.0)
    current_run_rate = models.FloatField(default=6.0)
    partnership_runs = models.IntegerField(default=0)
    partnership_balls = models.IntegerField(default=0)
    
    batsman_one = models.ForeignKey(Player, on_delete=models.SET_NULL, null=True, related_name='active_striker')
    batsman_one_runs = models.IntegerField(default=0)
    batsman_one_balls = models.IntegerField(default=0)
    batsman_two = models.ForeignKey(Player, on_delete=models.SET_NULL, null=True, related_name='active_non_striker')
    batsman_two_runs = models.IntegerField(default=0)
    batsman_two_balls = models.IntegerField(default=0)
    
    current_bowler = models.ForeignKey(Player, on_delete=models.SET_NULL, null=True, related_name='active_bowler')
    bowler_overs = models.FloatField(default=0.0)
    bowler_maidens = models.IntegerField(default=0)
    bowler_runs_conceded = models.IntegerField(default=0)
    bowler_wickets = models.IntegerField(default=0)
    
    recent_deliveries = models.CharField(max_length=100, default="1,0,4,W,0,6,1")

    def __str__(self):
        return f"Scoreboard - {self.match}"
        
    def get_recent_balls_list(self):
        return [b.strip() for b in self.recent_deliveries.split(',') if b.strip()]

class Commentary(models.Model):
    match = models.ForeignKey(Match, on_delete=models.CASCADE, related_name='commentaries')
    over_ball = models.CharField(max_length=10)
    event_type = models.CharField(max_length=10, default="1")
    headline = models.CharField(max_length=150)
    description = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-timestamp']

class MatchAnalysis(models.Model):
    match = models.OneToOneField(Match, on_delete=models.CASCADE, related_name='analysis')
    win_probability_team_a = models.IntegerField(default=50)
    win_probability_team_b = models.IntegerField(default=50)
    avg_first_inn_score = models.IntegerField(default=175)
    win_percentage_bat_first = models.IntegerField(default=50)
    win_percentage_bowl_first = models.IntegerField(default=50)
    key_insight = models.TextField(blank=True)

    def __str__(self):
        return f"Analytics - {self.match}"