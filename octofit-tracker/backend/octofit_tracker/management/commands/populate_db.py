from django.core.management.base import BaseCommand
from django.utils import timezone
from octofit_tracker.models import User, Team, Activity, Leaderboard, Workout
from datetime import datetime, timedelta
import random


class Command(BaseCommand):
    help = 'Populate the octofit_db database with test data'

    def handle(self, *args, **options):
        self.stdout.write('Clearing existing data...')
        
        # Delete existing data using Django ORM
        User.objects.all().delete()
        Team.objects.all().delete()
        Activity.objects.all().delete()
        Leaderboard.objects.all().delete()
        Workout.objects.all().delete()
        
        self.stdout.write(self.style.SUCCESS('Existing data cleared'))
        
        # Create Teams
        self.stdout.write('Creating teams...')
        team_marvel = Team.objects.create(
            name='Team Marvel',
            members=[],
            total_points=0
        )
        
        team_dc = Team.objects.create(
            name='Team DC',
            members=[],
            total_points=0
        )
        
        self.stdout.write(self.style.SUCCESS(f'Created teams: {team_marvel.name}, {team_dc.name}'))
        
        # Create Users (Superheroes)
        self.stdout.write('Creating users...')
        marvel_heroes = [
            {'name': 'Spider-Man', 'email': 'spiderman@marvel.com', 'points': 850},
            {'name': 'Iron Man', 'email': 'ironman@marvel.com', 'points': 920},
            {'name': 'Captain America', 'email': 'captainamerica@marvel.com', 'points': 780},
            {'name': 'Thor', 'email': 'thor@marvel.com', 'points': 890},
            {'name': 'Black Widow', 'email': 'blackwidow@marvel.com', 'points': 810},
            {'name': 'Hulk', 'email': 'hulk@marvel.com', 'points': 870},
        ]
        
        dc_heroes = [
            {'name': 'Batman', 'email': 'batman@dc.com', 'points': 900},
            {'name': 'Superman', 'email': 'superman@dc.com', 'points': 950},
            {'name': 'Wonder Woman', 'email': 'wonderwoman@dc.com', 'points': 880},
            {'name': 'Flash', 'email': 'flash@dc.com', 'points': 840},
            {'name': 'Aquaman', 'email': 'aquaman@dc.com', 'points': 790},
            {'name': 'Green Lantern', 'email': 'greenlantern@dc.com', 'points': 820},
        ]
        
        marvel_users = []
        dc_users = []
        
        for hero in marvel_heroes:
            user = User.objects.create(
                name=hero['name'],
                email=hero['email'],
                team='Team Marvel',
                total_points=hero['points']
            )
            marvel_users.append(user)
            team_marvel.members.append(hero['name'])
            team_marvel.total_points += hero['points']
        
        for hero in dc_heroes:
            user = User.objects.create(
                name=hero['name'],
                email=hero['email'],
                team='Team DC',
                total_points=hero['points']
            )
            dc_users.append(user)
            team_dc.members.append(hero['name'])
            team_dc.total_points += hero['points']
        
        team_marvel.save()
        team_dc.save()
        
        all_users = marvel_users + dc_users
        self.stdout.write(self.style.SUCCESS(f'Created {len(all_users)} superhero users'))
        
        # Create Activities
        self.stdout.write('Creating activities...')
        activity_types = ['Running', 'Cycling', 'Swimming', 'Weightlifting', 'Yoga', 'Boxing', 'CrossFit']
        
        for user in all_users:
            # Create 3-5 activities per user
            num_activities = random.randint(3, 5)
            for i in range(num_activities):
                activity_type = random.choice(activity_types)
                duration = random.randint(20, 90)
                points = duration * random.randint(5, 10)
                days_ago = random.randint(0, 30)
                
                Activity.objects.create(
                    user_id=str(user.id),
                    user_name=user.name,
                    activity_type=activity_type,
                    duration=duration,
                    points=points,
                    date=timezone.now() - timedelta(days=days_ago)
                )
        
        total_activities = Activity.objects.count()
        self.stdout.write(self.style.SUCCESS(f'Created {total_activities} activities'))
        
        # Create Leaderboard
        self.stdout.write('Creating leaderboard...')
        sorted_users = sorted(all_users, key=lambda x: x.total_points, reverse=True)
        
        for rank, user in enumerate(sorted_users, start=1):
            Leaderboard.objects.create(
                user_id=str(user.id),
                user_name=user.name,
                team=user.team,
                total_points=user.total_points,
                rank=rank
            )
        
        self.stdout.write(self.style.SUCCESS(f'Created leaderboard with {len(sorted_users)} entries'))
        
        # Create Workouts
        self.stdout.write('Creating workouts...')
        workouts_data = [
            {
                'name': 'Super Soldier Strength Training',
                'description': 'Captain America inspired full-body strength workout',
                'category': 'Strength',
                'difficulty': 'Advanced',
                'duration': 60,
                'points': 100
            },
            {
                'name': 'Web-Slinger Cardio',
                'description': 'Spider-Man inspired agility and cardio workout',
                'category': 'Cardio',
                'difficulty': 'Intermediate',
                'duration': 45,
                'points': 75
            },
            {
                'name': 'Amazonian Warrior Training',
                'description': 'Wonder Woman inspired combat fitness routine',
                'category': 'Mixed',
                'difficulty': 'Advanced',
                'duration': 50,
                'points': 90
            },
            {
                'name': 'Speed Force Sprint',
                'description': 'Flash inspired speed and endurance training',
                'category': 'Cardio',
                'difficulty': 'Intermediate',
                'duration': 30,
                'points': 60
            },
            {
                'name': 'Asgardian Power Lift',
                'description': 'Thor inspired heavy lifting workout',
                'category': 'Strength',
                'difficulty': 'Advanced',
                'duration': 55,
                'points': 95
            },
            {
                'name': 'Dark Knight Core',
                'description': 'Batman inspired core and flexibility workout',
                'category': 'Flexibility',
                'difficulty': 'Beginner',
                'duration': 25,
                'points': 50
            },
            {
                'name': 'Kryptonian Endurance',
                'description': 'Superman inspired long-distance endurance training',
                'category': 'Cardio',
                'difficulty': 'Advanced',
                'duration': 70,
                'points': 110
            },
            {
                'name': 'Arc Reactor HIIT',
                'description': 'Iron Man inspired high-intensity interval training',
                'category': 'Mixed',
                'difficulty': 'Intermediate',
                'duration': 40,
                'points': 80
            },
        ]
        
        for workout_data in workouts_data:
            Workout.objects.create(**workout_data)
        
        self.stdout.write(self.style.SUCCESS(f'Created {len(workouts_data)} workout routines'))
        
        # Summary
        self.stdout.write(self.style.SUCCESS('\n=== Database Population Complete ==='))
        self.stdout.write(self.style.SUCCESS(f'Teams: {Team.objects.count()}'))
        self.stdout.write(self.style.SUCCESS(f'Users: {User.objects.count()}'))
        self.stdout.write(self.style.SUCCESS(f'Activities: {Activity.objects.count()}'))
        self.stdout.write(self.style.SUCCESS(f'Leaderboard Entries: {Leaderboard.objects.count()}'))
        self.stdout.write(self.style.SUCCESS(f'Workouts: {Workout.objects.count()}'))
