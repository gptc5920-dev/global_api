"""
Tests for the agent API
"""

from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from agents_app.infrastructure.models import AgentModel
from agents_app.domain.agent import Agent
from agents_app.infrastructure.repository import AgentRepository


class CreateAgentAPITestCase(TestCase):
    """Test cases for the Create Agent API endpoint"""

    def setUp(self):
        """Set up test client"""
        self.client = APIClient()
        self.url = '/api/agents/signup/'

    def test_create_agent_success(self):
        """Test successful agent creation"""
        data = {
            'name': 'John Doe',
            'email': 'john@example.com',
            'password': 'securepass123'
        }
        response = self.client.post(self.url, data, format='json')

        # Check response status
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        # Check response data
        self.assertEqual(response.data['name'], 'John Doe')
        self.assertEqual(response.data['email'], 'john@example.com')
        self.assertTrue(response.data['is_active'])

        # Check agent was created in database
        self.assertTrue(AgentModel.objects.filter(email='john@example.com').exists())

    def test_create_agent_missing_name(self):
        """Test creation fails when name is missing"""
        data = {
            'email': 'john@example.com'
        }
        response = self.client.post(self.url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('name', response.data)

    def test_create_agent_missing_email(self):
        """Test creation fails when email is missing"""
        data = {
            'name': 'John Doe'
        }
        response = self.client.post(self.url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('email', response.data)

    def test_create_agent_invalid_email(self):
        """Test creation fails with invalid email"""
        data = {
            'name': 'John Doe',
            'email': 'not-an-email'
        }
        response = self.client.post(self.url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('email', response.data)

    def test_create_agent_duplicate_email(self):
        """Test creation fails with duplicate email"""
        # Create first agent
        AgentModel.objects.create(
            name='First Agent',
            email='duplicate@example.com'
        )

        # Try to create second agent with same email
        data = {
            'name': 'Second Agent',
            'email': 'duplicate@example.com',
            'password': 'securepass123'
        }
        response = self.client.post(self.url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('email', response.data)

    def test_create_agent_empty_name(self):
        """Test creation fails with empty name"""
        data = {
            'name': '   ',
            'email': 'john@example.com'
        }
        response = self.client.post(self.url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)


class AgentRepositoryTestCase(TestCase):
    """Test cases for the Agent Repository"""

    def setUp(self):
        """Set up test fixtures"""
        self.repository = AgentRepository()

    def test_save_agent(self):
        """Test saving an agent"""
        agent = Agent(name='John Doe', email='john@example.com')

        saved_agent = self.repository.save(agent)

        self.assertIsNotNone(saved_agent.id)
        self.assertEqual(saved_agent.name, 'John Doe')
        self.assertEqual(saved_agent.email, 'john@example.com')
        self.assertTrue(saved_agent.is_active)

    def test_get_agent_by_id(self):
        """Test retrieving agent by ID"""
        # Create an agent first
        agent_model = AgentModel.objects.create(
            name='Jane Doe',
            email='jane@example.com'
        )

        # Retrieve it using repository
        agent = self.repository.get_by_id(agent_model.id)

        self.assertEqual(agent.id, agent_model.id)
        self.assertEqual(agent.name, 'Jane Doe')
        self.assertEqual(agent.email, 'jane@example.com')

    def test_get_agent_by_email(self):
        """Test retrieving agent by email"""
        # Create an agent first
        AgentModel.objects.create(
            name='Bob Smith',
            email='bob@example.com'
        )

        # Retrieve it using repository
        agent = self.repository.get_by_email('bob@example.com')

        self.assertEqual(agent.name, 'Bob Smith')
        self.assertEqual(agent.email, 'bob@example.com')


class AgentDomainTestCase(TestCase):
    """Test cases for the Agent domain entity"""

    def test_agent_creation(self):
        """Test creating an Agent domain object"""
        agent = Agent(
            name='Alice Johnson',
            email='alice@example.com',
            is_active=True
        )

        self.assertEqual(agent.name, 'Alice Johnson')
        self.assertEqual(agent.email, 'alice@example.com')
        self.assertTrue(agent.is_active)
        self.assertIsNone(agent.id)

    def test_agent_with_id(self):
        """Test creating an Agent with an ID"""
        agent = Agent(
            name='Bob Johnson',
            email='bob@example.com',
            agent_id=1
        )

        self.assertEqual(agent.id, 1)

    def test_agent_repr(self):
        """Test Agent string representation"""
        agent = Agent(
            agent_id=1,
            name='Charlie Brown',
            email='charlie@example.com'
        )

        repr_str = repr(agent)
        self.assertIn('Charlie Brown', repr_str)
        self.assertIn('charlie@example.com', repr_str)
