#!/usr/bin/env python
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'emdcbackend.settings')
sys.path.append('backend/emdcbackend')
django.setup()

from emdcbackend.models import Judge, Teams, MapScoresheetToTeamJudge, Contest, MapContestToTeam, MapContestToJudge, JudgeClusters

def check_data():
    print("=== Database Check ===")
    print(f"Judges: {Judge.objects.count()}")
    print(f"Teams: {Teams.objects.count()}")
    print(f"Contests: {Contest.objects.count()}")
    print(f"MapScoresheetToTeamJudge: {MapScoresheetToTeamJudge.objects.count()}")
    print(f"MapContestToTeam: {MapContestToTeam.objects.count()}")
    print(f"MapContestToJudge: {MapContestToJudge.objects.count()}")
    print(f"JudgeClusters: {JudgeClusters.objects.count()}")

    print("\n=== Judges ===")
    for judge in Judge.objects.all():
        print(f"ID: {judge.id}, Name: {judge.first_name} {judge.last_name}, Contest: {judge.contestid}")

    print("\n=== Teams ===")
    for team in Teams.objects.all():
        print(f"ID: {team.id}, Name: {team.team_name}, Contest: {team.contestid}")

    print("\n=== Contests ===")
    for contest in Contest.objects.all():
        print(f"ID: {contest.id}, Name: {contest.name}, Open: {contest.is_open}")

if __name__ == "__main__":
    check_data()
