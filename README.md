# Agent API - Clean Architecture Implementation

A simple Django REST Framework API for managing agents, built using Clean Architecture principles.

## Project Structure

```
API/
├── config/                          # Django project configuration
│   ├── __init__.py
│   ├── settings.py                 # Django settings
│   ├── urls.py                     # Main URL routing
│   └── wsgi.py                     # WSGI application
├── agents_app/                     # Main application
│   ├── domain/                     # Domain layer (Business logic)
│   │   ├── __init__.py
│   │   └── agent.py               # Agent domain entity (Pure Python)
│   ├── application/                # Application layer (Use cases)
│   │   ├── __init__.py
│   │   └── use_cases.py           # CreateAgentUseCase
│   ├── infrastructure/             # Infrastructure layer (Database)
│   │   ├── __init__.py
│   │   ├── models.py              # AgentModel (Django ORM)
│   │   └── repository.py          # AgentRepository (Persistence)
│   ├── api/                        # Presentation layer (HTTP API)
│   │   ├── __init__.py
│   │   ├── urls.py                # API URL routing
│   │   ├── views.py               # API views
│   │   └── serializers.py         # Request/response serialization
│   ├── migrations/                 # Database migrations
│   ├── apps.py                     # Django app config
│   └── __init__.py
├── manage.py                       # Django management command
├── requirements.txt                # Python dependencies
└── README.md                       # This file
```

## Architecture Layers

### 1. Domain Layer (`domain/`)
- **Pure Python** - No Django dependencies
- Contains the `Agent` class representing the core business entity
- Defines business rules and constraints

### 2. Application Layer (`application/`)
- Contains use cases that orchestrate domain logic
- `CreateAgentUseCase`: Handles the business logic for creating agents
- Depends on the repository interface for persistence

### 3. Infrastructure Layer (`infrastructure/`)
- **Django Models**: `AgentModel` for database persistence
- **Repository Pattern**: `AgentRepository` implements agent storage
- Separates domain objects from database concerns
- Converts between domain objects and database models

### 4. API Layer (`api/`)
- **Serializers**: Validate and transform request/response data
- **Views**: Handle HTTP requests using REST framework
- **URLs**: Define API endpoints

## Setup Instructions

### 1. Create Virtual Environment
```bash
python -m venv venv
```

### 2. Activate Virtual Environment
**Windows:**
```bash
venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Create Database Migrations
```bash
python manage.py makemigrations agents_app
```

### 5. Apply Migrations
```bash
python manage.py migrate
```

### 6. Run Development Server
```bash
python manage.py runserver
```

The server will start at `http://127.0.0.1:8000/`

## API Endpoints

### Create Agent
- **URL**: `POST /api/agents/create/`
- **Content-Type**: `application/json`

**Request:**
```json
{
  "name": "John Doe",
  "email": "john@example.com"
}
```

**Response (201 Created):**
```json
{
  "id": 1,
  "name": "John Doe",
  "email": "john@example.com",
  "is_active": true,
  "created_at": "2026-03-16T10:30:00Z",
  "updated_at": "2026-03-16T10:30:00Z"
}
```

**Error Response (400 Bad Request):**
```json
{
  "email": ["An agent with this email already exists."]
}
```

## Example Usage with cURL

```bash
curl -X POST http://127.0.0.1:8000/api/agents/create/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com"
  }'
```

## Testing the API

You can test the API using:
- **cURL**: Command line HTTP client
- **Postman**: GUI API testing tool
- **Python requests**: 
  ```python
  import requests
  
  data = {
      "name": "Jane Doe",
      "email": "jane@example.com"
  }
  response = requests.post("http://127.0.0.1:8000/api/agents/create/", json=data)
  print(response.json())
  ```

## Clean Architecture Benefits

1. **Separation of Concerns**: Each layer has a specific responsibility
2. **Testability**: Domain logic can be tested without Django
3. **Maintainability**: Clear structure makes code easier to understand
4. **Flexibility**: Easy to swap implementations (e.g., change database)
5. **Reusability**: Use cases can be used in different contexts (CLI, API, etc.)

## Files Overview

- **agent.py**: Pure Python domain entity
- **use_cases.py**: Business logic orchestration
- **models.py**: Django ORM models
- **repository.py**: Data persistence abstraction
- **views.py**: HTTP request handling
- **serializers.py**: Data validation and transformation
