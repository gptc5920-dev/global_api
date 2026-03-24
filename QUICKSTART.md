# Quick Start Guide

## Installation and Setup

### 1. Clone or Navigate to Project
```bash
cd API
```

### 2. Create Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Setup Database
```bash
python manage.py makemigrations agents_app
python manage.py migrate
```

### 5. Run Server
```bash
python manage.py runserver
```

Server will be available at: `http://127.0.0.1:8000/`

## API Usage

### Create an Agent

**Using cURL:**
```bash
curl -X POST http://127.0.0.1:8000/api/agents/create/ \
  -H "Content-Type: application/json" \
  -d '{"name": "John Doe", "email": "john@example.com"}'
```

**Using Python:**
```python
import requests

response = requests.post(
    'http://127.0.0.1:8000/api/agents/create/',
    json={'name': 'John Doe', 'email': 'john@example.com'}
)

print(response.json())
# Output:
# {
#   'id': 1,
#   'name': 'John Doe',
#   'email': 'john@example.com',
#   'is_active': True,
#   'created_at': '2026-03-16T10:30:00Z',
#   'updated_at': '2026-03-16T10:30:00Z'
# }
```

**Using JavaScript Fetch:**
```javascript
fetch('http://127.0.0.1:8000/api/agents/create/', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    name: 'John Doe',
    email: 'john@example.com'
  })
})
.then(response => response.json())
.then(data => console.log(data));
```

## Error Handling

### Duplicate Email
```bash
curl -X POST http://127.0.0.1:8000/api/agents/create/ \
  -H "Content-Type: application/json" \
  -d '{"name": "Jane Doe", "email": "john@example.com"}'
```

Response (400):
```json
{
  "email": ["An agent with this email already exists."]
}
```

### Missing Field
```bash
curl -X POST http://127.0.0.1:8000/api/agents/create/ \
  -H "Content-Type: application/json" \
  -d '{"name": "Jane Doe"}'
```

Response (400):
```json
{
  "email": ["This field is required."]
}
```

### Invalid Email
```bash
curl -X POST http://127.0.0.1:8000/api/agents/create/ \
  -H "Content-Type: application/json" \
  -d '{"name": "Jane Doe", "email": "not-an-email"}'
```

Response (400):
```json
{
  "email": ["Enter a valid email address."]
}
```

## Running Tests

```bash
python manage.py test agents_app
```

This will run all test cases in the `agents_app/tests.py` file.

## Project Structure Summary

- **Domain**: `agents_app/domain/agent.py` - Pure Python Agent class
- **Use Cases**: `agents_app/application/use_cases.py` - Business logic
- **Database**: `agents_app/infrastructure/models.py` & `repository.py` - Data persistence
- **API**: `agents_app/api/` - REST endpoints and serializers

## Key Files

- `manage.py` - Django management command
- `config/settings.py` - Django configuration
- `config/urls.py` - Main URL routing
- `agents_app/api/urls.py` - API URL routing
- `agents_app/api/views.py` - API endpoint implementation
- `requirements.txt` - Python dependencies

Enjoy using the Agent API! 🚀
