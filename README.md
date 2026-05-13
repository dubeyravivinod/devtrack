# DevTrack - Engineering Issue Tracking Backend API

A minimal Django backend for tracking engineering issues, similar to a stripped-down GitHub Issues. Engineers report bugs, assign priorities, and track status.

## Project Structure

```
devtrack/
├── manage.py
├── reporters.json          # JSON storage for reporters
├── issues.json             # JSON storage for issues
├── devtrack/               # Project configuration
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
└── issues/                 # Issue tracking app
    ├── models.py           # OOP classes: BaseEntity, Reporter, Issue, subclasses
    ├── views.py            # API endpoint handlers
    ├── urls.py             # URL routing
    └── migrations/
```

## How to Run

### Prerequisites
- Python 3.8+
- Django 6.0.5

### Installation and Setup

1. Navigate to the project directory:
```bash
cd e:\Django Projects\devtrack
```

2. Install dependencies (if needed):
```bash
pip install django
```

3. Run the development server:
```bash
python manage.py runserver
```

The server will start at `http://localhost:8000/`

## API Endpoints

### Reporter Endpoints

#### POST /api/reporters/
Create a new reporter.

**Request Body:**
```json
{
  "id": 1,
  "name": "Alice Johnson",
  "email": "alice@example.com",
  "team": "frontend"
}
```

**Valid teams:** `backend`, `frontend`, `devops`, `qa`, `design`

**Response (201 Created):**
```json
{
  "id": 1,
  "name": "Alice Johnson",
  "email": "alice@example.com",
  "team": "frontend"
}
```

**Error Response (400 Bad Request):**
```json
{
  "error": "Invalid email"
}
```

---

#### GET /api/reporters/
Get all reporters.

**Response (200 OK):**
```json
[
  {
    "id": 1,
    "name": "Alice Johnson",
    "email": "alice@example.com",
    "team": "frontend"
  },
  {
    "id": 2,
    "name": "Bob Smith",
    "email": "bob@example.com",
    "team": "backend"
  }
]
```

---

#### GET /api/reporters/?id=1
Get a single reporter by ID.

**Response (200 OK):**
```json
{
  "id": 1,
  "name": "Alice Johnson",
  "email": "alice@example.com",
  "team": "frontend"
}
```

**Error Response (404 Not Found):**
```json
{
  "error": "Reporter not found"
}
```

---

### Issue Endpoints

#### POST /api/issues/
Create a new issue.

**Request Body:**
```json
{
  "id": 1,
  "title": "Login button not working on mobile",
  "description": "Users on iOS 17 cannot tap the login button",
  "status": "open",
  "priority": "critical",
  "reporter_id": 1
}
```

**Valid statuses:** `open`, `in_progress`, `resolved`, `closed`  
**Valid priorities:** `low`, `medium`, `high`, `critical`

**Response (201 Created):**
```json
{
  "id": 1,
  "title": "Login button not working on mobile",
  "description": "Users on iOS 17 cannot tap the login button",
  "status": "open",
  "priority": "critical",
  "reporter_id": 1,
  "created_at": "2026-05-13 14:23:45.123456",
  "message": "[URGENT] Login button not working on mobile — needs immediate attention"
}
```

**Error Response (400 Bad Request):**
```json
{
  "error": "Title cannot be empty"
}
```

---

#### GET /api/issues/
Get all issues.

**Response (200 OK):**
```json
[
  {
    "id": 1,
    "title": "Login button not working on mobile",
    "description": "Users on iOS 17 cannot tap the login button",
    "status": "open",
    "priority": "critical",
    "reporter_id": 1,
    "created_at": "2026-05-13 14:23:45.123456",
    "message": "[URGENT] Login button not working on mobile — needs immediate attention"
  }
]
```

---

#### GET /api/issues/?id=1
Get a single issue by ID.

**Response (200 OK):**
```json
{
  "id": 1,
  "title": "Login button not working on mobile",
  "description": "Users on iOS 17 cannot tap the login button",
  "status": "open",
  "priority": "critical",
  "reporter_id": 1,
  "created_at": "2026-05-13 14:23:45.123456",
  "message": "[URGENT] Login button not working on mobile — needs immediate attention"
}
```

**Error Response (404 Not Found):**
```json
{
  "error": "Issue not found"
}
```

---

#### GET /api/issues/?status=open
Get all issues filtered by status.

**Response (200 OK):**
```json
[
  {
    "id": 1,
    "title": "Login button not working on mobile",
    "description": "Users on iOS 17 cannot tap the login button",
    "status": "open",
    "priority": "critical",
    "reporter_id": 1,
    "created_at": "2026-05-13 14:23:45.123456",
    "message": "[URGENT] Login button not working on mobile — needs immediate attention"
  },
  {
    "id": 3,
    "title": "Update dependencies",
    "description": "Update npm packages to latest stable versions",
    "status": "open",
    "priority": "low",
    "reporter_id": 1,
    "created_at": "2026-05-13 08:00:00.123456",
    "message": "Update dependencies — low priority, handle when free"
  }
]
```

---

## Testing with Postman

### Success Case: Create Critical Issue
**Endpoint:** POST http://localhost:8000/api/issues/

**Request:**
```json
{
  "id": 11,
  "title": "Critical database issue",
  "description": "Data corruption detected",
  "status": "open",
  "priority": "critical",
  "reporter_id": 2
}
```

**Response (201 Created):**
```json
{
  "id": 11,
  "title": "Critical database issue",
  "description": "Data corruption detected",
  "status": "open",
  "priority": "critical",
  "reporter_id": 2,
  "created_at": "2026-05-13 14:30:22.456789",
  "message": "[URGENT] Critical database issue — needs immediate attention"
}
```

### Success Case: Create Medium Priority Issue
**Endpoint:** POST http://localhost:8000/api/issues/

**Request:**
```json
{
  "id": 10,
  "title": "Cache optimization needed",
  "description": "Page load times are slow",
  "status": "open",
  "priority": "medium",
  "reporter_id": 1
}
```

**Response (201 Created):**
```json
{
  "id": 10,
  "title": "Cache optimization needed",
  "description": "Page load times are slow",
  "status": "open",
  "priority": "medium",
  "reporter_id": 1,
  "created_at": "2026-05-13 14:28:15.789012",
  "message": "Cache optimization needed [medium]"
}
```

### Failure Case: Empty Title
**Endpoint:** POST http://localhost:8000/api/issues/

**Request:**
```json
{
  "id": 12,
  "title": "",
  "description": "Invalid issue",
  "status": "open",
  "priority": "low",
  "reporter_id": 1
}
```

**Response (400 Bad Request):**
```json
{
  "error": "Title cannot be empty"
}
```

### Failure Case: Invalid Status
**Endpoint:** POST http://localhost:8000/api/issues/

**Request:**
```json
{
  "id": 13,
  "title": "Some issue",
  "description": "Test",
  "status": "pending",
  "priority": "high",
  "reporter_id": 1
}
```

**Response (400 Bad Request):**
```json
{
  "error": "Status must be one of: open, in_progress, resolved, closed"
}
```

---

## Design Decisions

### 1. **Object-Oriented Design with Inheritance (Part A & B)**

**Decision:** Created an abstract base class `BaseEntity` with two key methods:
- `validate()`: Abstract method enforcing validation in subclasses
- `to_dict()`: Concrete method for serialization to JSON

**Reasoning:**
- Establishes a contract for all entities to validate their own data
- Enables single responsibility: each entity is responsible for its own validation logic
- Provides a common interface for converting objects to dictionaries for JSON responses
- Makes the codebase extensible—new entity types can inherit from BaseEntity without duplicating code

### 2. **Polymorphism with Subclasses (Part B)**

**Decision:** Created `CriticalIssue` and `LowPriorityIssue` as subclasses of `Issue` that override the `describe()` method.

**Reasoning:**
- Allows different issue types to format their descriptions differently based on priority
- The `describe()` method is used in API responses to provide contextual information to the client
- Critical issues use `[URGENT]` prefix to signal urgency
- Low-priority issues use casual language ("handle when free")
- Medium and high priority issues use the base class generic format
- This demonstrates the open/closed principle: extending functionality without modifying existing code

### 3. **JSON File Storage**

**Decision:** Used JSON files (`reporters.json` and `issues.json`) instead of a database.

**Reasoning:**
- Simplicity for a minimal MVP—no database setup required
- Files are located at the project root for easy access
- Each view function loads/saves JSON on each request
- Suitable for learning and prototyping; can be easily replaced with Django ORM (models.py) in production

### 4. **Validation at the Model Level**

**Decision:** All validation logic is in the model classes, not in the views.

**Reasoning:**
- Ensures data integrity regardless of how an entity is created (API, batch import, etc.)
- DRY principle: validation logic is defined once and reused everywhere
- Makes the code testable: you can test `Reporter.validate()` independently of views
- Clear separation of concerns: models handle what's valid; views handle HTTP

### 5. **One-to-Many Relationship (Reporter → Issues)**

**Decision:** Stored `reporter_id` inside the Issue, not a list of issues inside the Reporter.

**Reasoning:**
- Follows relational database best practices
- Avoids data duplication if an issue is updated
- Makes queries simpler: get issues by reporter_id without traversing nested data structures
- Matches standard SQL design patterns

### 6. **Query Parameters for Filtering**

**Decision:** Used URL query parameters (`?id=1`, `?status=open`) instead of path parameters.

**Reasoning:**
- Query parameters are idiomatic for optional filtering in REST APIs
- A single endpoint (`/api/issues/`) handles multiple use cases (get all, get by ID, get by status)
- Query string keys describe what filter is being applied
- Easier to extend in the future (e.g., `?status=open&priority=critical`)

---

## Testing Summary

All endpoints have been tested and verified working:

✅ **GET /api/reporters/** - Returns all reporters  
✅ **GET /api/reporters/?id=1** - Returns single reporter  
✅ **POST /api/reporters/** - Creates new reporter with validation  
✅ **GET /api/issues/** - Returns all issues  
✅ **GET /api/issues/?id=1** - Returns single issue with describe() message  
✅ **GET /api/issues/?status=open** - Filters issues by status  
✅ **POST /api/issues/** - Creates new issue  
✅ **POST /api/issues/ (critical)** - CriticalIssue subclass with [URGENT] message  
✅ **POST /api/issues/ (low)** - LowPriorityIssue subclass with casual message  
✅ **POST /api/issues/ (medium)** - Base Issue class with generic message  
✅ **Validation Errors** - Returns 400 with descriptive error messages  

---

## Future Enhancements

- Replace JSON file storage with Django ORM (models.py) and a database
- Add authentication and authorization
- Add pagination for large result sets
- Add update (PUT/PATCH) and delete (DELETE) endpoints
- Add timestamps for created_at and updated_at
- Add full-text search capability
- Containerize with Docker for deployment
