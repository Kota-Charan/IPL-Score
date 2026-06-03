from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('live-score/', views.live_score, name='live_score'),
    path('team-a/', views.team_a_view, name='team_a'),
    path('team-b/', views.team_b_view, name='team_b'),
    path('analyze/', views.analyze, name='analyze'),
]