from django.shortcuts import render
from .models import Team, Match, LiveScoreboard, Commentary, MatchAnalysis

def home(request):
    # Fetch teams for the homepage navigation cards
    teams = Team.objects.all()
    team_a = teams[0] if teams.count() > 0 else None
    team_b = teams[1] if teams.count() > 1 else None
    
    live_match = Match.objects.filter(status='LIVE').first()
    
    context = {
        'team_a': team_a,
        'team_b': team_b,
        'live_match': live_match
    }
    return render(request, "Score/index.html", context)

def live_score(request):
    live_data = LiveScoreboard.objects.select_related(
        'match__team_a', 'match__team_b', 'batsman_one', 'batsman_two', 'current_bowler'
    ).first()
    
    commentaries = []
    if live_data:
        commentaries = Commentary.objects.filter(match=live_data.match)
        
    return render(request, "Score/live_score.html", {
        'live_data': live_data,
        'commentaries': commentaries
    })

def team_a_view(request):
    team = Team.objects.first()
    players = Player.objects.filter(team=team) if team else []
    return render(request, "Score/team_A.html", {'team': team, 'players': players})

def team_b_view(request):
    teams = Team.objects.all()
    team = teams[1] if teams.count() > 1 else None
    players = Player.objects.filter(team=team) if team else []
    return render(request, "Score/team_B.html", {'team': team, 'players': players})

def analyze(request):
    analysis = MatchAnalysis.objects.select_related('match__team_a', 'match__team_b').first()
    
    h2h_history = ['W', 'L', 'W', 'W', 'L', 'W', 'L', 'L', 'W', 'W']
    venue_stats = {
        'avg_score': 172,
        'bat_first_win': 48,
        'bowl_first_win': 52
    }

    # Set initial default values for the sliders
    selected_wickets = 4
    selected_rrr = 11.4
    selected_overs = 3.4

    sim_odds_a = 58
    sim_odds_b = 42

    if request.method == "POST":
        # Capture the custom values the user actually selected
        selected_wickets = int(request.POST.get('wickets', 4))
        selected_rrr = float(request.POST.get('rrr', 11.4))
        selected_overs = float(request.POST.get('overs', 3.4))
        
        # Run your mathematical prediction simulator logic
        sim_odds_b = min(95, max(5, int((selected_rrr * 3) + (selected_wickets * 7) - (selected_overs * 2))))
        sim_odds_a = 100 - sim_odds_b

    return render(request, "Score/analyze.html", {
        'analysis': analysis,
        'h2h': h2h_history,
        'venue': venue_stats,
        'sim_odds_a': sim_odds_a,
        'sim_odds_b': sim_odds_b,
        # ◄ PASS THE VALUE STATE STRINGS BACK TO HTML TEMPLATE BLOCKS HERE:
        'selected_wickets': selected_wickets,
        'selected_rrr': selected_rrr,
        'selected_overs': selected_overs,
    })