#!/usr/bin/env python
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'emdcbackend.settings')
sys.path.append('backend/emdcbackend')
django.setup()

from emdcbackend.models import Judge, Teams, MapScoresheetToTeamJudge, Contest, MapContestToTeam, MapContestToJudge, Scoresheet

def setup_test_data():
    print("=== Setting up test data ===")

    # Check existing data
    judges = Judge.objects.all()
    teams = Teams.objects.all()
    contests = Contest.objects.all()
    mappings = MapScoresheetToTeamJudge.objects.all()

    print(f"Existing judges: {judges.count()}")
    print(f"Existing teams: {teams.count()}")
    print(f"Existing contests: {contests.count()}")
    print(f"Existing mappings: {mappings.count()}")

    if judges.count() == 0:
        print("No judges found. Creating a test judge...")
        judge = Judge.objects.create(
            first_name="Test",
            last_name="Judge",
            phone_number="123-456-7890",
            contestid=1,
            presentation=True,
            journal=True
        )
        print(f"Created judge: {judge.id}")

    if teams.count() == 0:
        print("No teams found. Creating test teams...")
        if contests.count() == 0:
            contest = Contest.objects.create(
                name="Test Contest",
                date="2024-12-01",
                is_open=True,
                is_tabulated=False
            )
            print(f"Created contest: {contest.id}")

        for i in range(3):
            team = Teams.objects.create(
                team_name=f"Team {i+1}",
                school_name=f"School {i+1}",
                contestid=contest.id if 'contest' in locals() else 1
            )
            print(f"Created team: {team.id}")

    # Create scoresheet mappings for the judge
    judge = Judge.objects.first()
    teams_list = list(Teams.objects.all())
    contest = Contest.objects.first()

    if judge and teams_list and contest:
        print(f"Creating scoresheet mappings for judge {judge.id}...")

        for team in teams_list:
            # Create a scoresheet for this team-judge combination
            scoresheet = Scoresheet.objects.create(
                teamid=team.id,
                judgeid=judge.id,
                sheetType=1,  # Presentation
                field1=0, field2=0, field3=0, field4=0, field5=0,
                field6=0, field7=0, field8=0, field9=0, field10=0,
                field11=0, field12=0, field13=0, field14=0, field15=0,
                field16=0, field17=0, field18=0, field19=0, field20=0
            )

            # Create the mapping
            mapping = MapScoresheetToTeamJudge.objects.create(
                teamid=team.id,
                judgeid=judge.id,
                scoresheetid=scoresheet.id,
                sheetType=1
            )
            print(f"Created mapping: judge {judge.id} -> team {team.id}")

        # Create contest-team and contest-judge mappings
        MapContestToTeam.objects.get_or_create(contestid=contest.id, teamid=team.id)
        MapContestToJudge.objects.get_or_create(contestid=contest.id, judgeid=judge.id)

    print("=== Test data setup complete ===")
    print(f"Judges: {Judge.objects.count()}")
    print(f"Teams: {Teams.objects.count()}")
    print(f"Mappings: {MapScoresheetToTeamJudge.objects.count()}")

if __name__ == "__main__":
    setup_test_data()
