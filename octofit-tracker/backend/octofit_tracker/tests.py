from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from .models import User, Team, Activity, Leaderboard, Workout
from datetime import datetime
from django.utils import timezone


class UserModelTest(TestCase):
    """Test cases for User model"""
    
    def setUp(self):
        self.user = User.objects.create(
            name='Test Hero',
            email='testhero@test.com',
            team='Test Team',
            total_points=100
        )
    
    def test_user_creation(self):
        """Test user is created correctly"""
        self.assertEqual(self.user.name, 'Test Hero')
        self.assertEqual(self.user.email, 'testhero@test.com')
        self.assertEqual(self.user.total_points, 100)
    
    def test_user_str(self):
        """Test user string representation"""
        self.assertEqual(str(self.user), 'Test Hero')


class TeamModelTest(TestCase):
    """Test cases for Team model"""
    
    def setUp(self):
        self.team = Team.objects.create(
            name='Test Team',
            members=['Hero1', 'Hero2'],
            total_points=500
        )
    
    def test_team_creation(self):
        """Test team is created correctly"""
        self.assertEqual(self.team.name, 'Test Team')
        self.assertEqual(len(self.team.members), 2)
        self.assertEqual(self.team.total_points, 500)
    
    def test_team_str(self):
        """Test team string representation"""
        self.assertEqual(str(self.team), 'Test Team')


class ActivityModelTest(TestCase):
    """Test cases for Activity model"""
    
    def setUp(self):
        self.activity = Activity.objects.create(
            user_id='1',
            user_name='Test Hero',
            activity_type='Running',
            duration=30,
            points=50,
            date=timezone.now()
        )
    
    def test_activity_creation(self):
        """Test activity is created correctly"""
        self.assertEqual(self.activity.user_name, 'Test Hero')
        self.assertEqual(self.activity.activity_type, 'Running')
        self.assertEqual(self.activity.duration, 30)
    
    def test_activity_str(self):
        """Test activity string representation"""
        self.assertEqual(str(self.activity), 'Test Hero - Running')


class WorkoutModelTest(TestCase):
    """Test cases for Workout model"""
    
    def setUp(self):
        self.workout = Workout.objects.create(
            name='Test Workout',
            description='Test description',
            category='Strength',
            difficulty='Beginner',
            duration=45,
            points=75
        )
    
    def test_workout_creation(self):
        """Test workout is created correctly"""
        self.assertEqual(self.workout.name, 'Test Workout')
        self.assertEqual(self.workout.category, 'Strength')
        self.assertEqual(self.workout.difficulty, 'Beginner')
    
    def test_workout_str(self):
        """Test workout string representation"""
        self.assertEqual(str(self.workout), 'Test Workout')


class APIEndpointsTest(APITestCase):
    """Test cases for REST API endpoints"""
    
    def setUp(self):
        """Set up test data"""
        self.user = User.objects.create(
            name='API Test Hero',
            email='apitest@test.com',
            team='Test Team',
            total_points=150
        )
        
        self.team = Team.objects.create(
            name='API Test Team',
            members=['API Test Hero'],
            total_points=150
        )
        
        self.workout = Workout.objects.create(
            name='API Test Workout',
            description='Test workout for API',
            category='Cardio',
            difficulty='Intermediate',
            duration=40,
            points=80
        )
    
    def test_api_root(self):
        """Test API root endpoint"""
        url = reverse('api-root')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('users', response.data)
        self.assertIn('teams', response.data)
        self.assertIn('activities', response.data)
        self.assertIn('leaderboard', response.data)
        self.assertIn('workouts', response.data)
    
    def test_users_list(self):
        """Test users list endpoint"""
        url = reverse('user-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.data), 1)
    
    def test_users_detail(self):
        """Test user detail endpoint"""
        url = reverse('user-detail', args=[self.user.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], 'API Test Hero')
    
    def test_teams_list(self):
        """Test teams list endpoint"""
        url = reverse('team-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.data), 1)
    
    def test_teams_detail(self):
        """Test team detail endpoint"""
        url = reverse('team-detail', args=[self.team.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], 'API Test Team')
    
    def test_workouts_list(self):
        """Test workouts list endpoint"""
        url = reverse('workout-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(response.data), 1)
    
    def test_workouts_detail(self):
        """Test workout detail endpoint"""
        url = reverse('workout-detail', args=[self.workout.id])
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], 'API Test Workout')
    
    def test_create_user(self):
        """Test creating a new user"""
        url = reverse('user-list')
        data = {
            'name': 'New Hero',
            'email': 'newhero@test.com',
            'team': 'New Team',
            'total_points': 0
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(User.objects.count(), 2)
        self.assertEqual(User.objects.latest('id').name, 'New Hero')
    
    def test_create_workout(self):
        """Test creating a new workout"""
        url = reverse('workout-list')
        data = {
            'name': 'New Test Workout',
            'description': 'New workout description',
            'category': 'Strength',
            'difficulty': 'Advanced',
            'duration': 60,
            'points': 100
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Workout.objects.count(), 2)
