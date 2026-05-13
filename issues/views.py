import json
import os
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
from .models import Reporter, Issue, CriticalIssue, LowPriorityIssue


# File paths for JSON storage
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPORTERS_FILE = os.path.join(BASE_DIR, 'reporters.json')
ISSUES_FILE = os.path.join(BASE_DIR, 'issues.json')


def _load_json(filepath):
    """Load JSON from file, return empty list if file doesn't exist."""
    if not os.path.exists(filepath):
        return []
    try:
        with open(filepath, 'r') as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return []


def _save_json(filepath, data):
    """Save data to JSON file."""
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=2)


# ========== REPORTER ENDPOINTS ==========

@csrf_exempt
@require_http_methods(["GET", "POST"])
def reporters(request):
    """Handle GET all reporters and POST new reporter."""
    if request.method == 'POST':
        return create_reporter(request)
    return get_reporters(request)


def get_reporters(request):
    """GET /api/reporters/ - Get all reporters or single by ID."""
    reporter_id = request.GET.get('id')
    
    reporters_data = _load_json(REPORTERS_FILE)
    
    if reporter_id:
        try:
            reporter_id = int(reporter_id)
            for reporter in reporters_data:
                if reporter['id'] == reporter_id:
                    return JsonResponse(reporter, status=200)
            return JsonResponse({'error': 'Reporter not found'}, status=404)
        except ValueError:
            return JsonResponse({'error': 'Invalid reporter ID'}, status=400)
    
    return JsonResponse(reporters_data, safe=False, status=200)


def create_reporter(request):
    """POST /api/reporters/ - Create a new reporter."""
    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)
    
    try:
        reporter = Reporter(
            id=data.get('id'),
            name=data.get('name'),
            email=data.get('email'),
            team=data.get('team')
        )
        reporter.validate()
    except (KeyError, TypeError) as e:
        return JsonResponse({'error': 'Missing required fields'}, status=400)
    except ValueError as e:
        return JsonResponse({'error': str(e)}, status=400)
    
    reporters_data = _load_json(REPORTERS_FILE)
    
    # Check if ID already exists
    if any(r['id'] == reporter.id for r in reporters_data):
        return JsonResponse({'error': 'Reporter ID already exists'}, status=409)
    
    reporters_data.append(reporter.to_dict())
    _save_json(REPORTERS_FILE, reporters_data)
    
    return JsonResponse(reporter.to_dict(), status=201)


# ========== ISSUE ENDPOINTS ==========

@csrf_exempt
@require_http_methods(["GET", "POST"])
def issues(request):
    """Handle GET issues and POST new issue."""
    if request.method == 'POST':
        return create_issue(request)
    return get_issues(request)


def get_issues(request):
    """GET /api/issues/ - Get all issues or filter by ID/status."""
    issue_id = request.GET.get('id')
    status = request.GET.get('status')
    
    issues_data = _load_json(ISSUES_FILE)
    
    if issue_id:
        try:
            issue_id = int(issue_id)
            for issue in issues_data:
                if issue['id'] == issue_id:
                    return JsonResponse(issue, status=200)
            return JsonResponse({'error': 'Issue not found'}, status=404)
        except ValueError:
            return JsonResponse({'error': 'Invalid issue ID'}, status=400)
    
    if status:
        filtered_issues = [i for i in issues_data if i.get('status') == status]
        return JsonResponse(filtered_issues, safe=False, status=200)
    
    return JsonResponse(issues_data, safe=False, status=200)


def create_issue(request):
    """POST /api/issues/ - Create a new issue."""
    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)
    
    try:
        # Instantiate the correct subclass based on priority
        priority = data.get('priority')
        
        if priority == 'critical':
            issue = CriticalIssue(
                id=data.get('id'),
                title=data.get('title'),
                description=data.get('description'),
                status=data.get('status'),
                priority=priority,
                reporter_id=data.get('reporter_id'),
                created_at=data.get('created_at')
            )
        elif priority == 'low':
            issue = LowPriorityIssue(
                id=data.get('id'),
                title=data.get('title'),
                description=data.get('description'),
                status=data.get('status'),
                priority=priority,
                reporter_id=data.get('reporter_id'),
                created_at=data.get('created_at')
            )
        else:
            issue = Issue(
                id=data.get('id'),
                title=data.get('title'),
                description=data.get('description'),
                status=data.get('status'),
                priority=priority,
                reporter_id=data.get('reporter_id'),
                created_at=data.get('created_at')
            )
        
        issue.validate()
    except (KeyError, TypeError) as e:
        return JsonResponse({'error': 'Missing required fields'}, status=400)
    except ValueError as e:
        return JsonResponse({'error': str(e)}, status=400)
    
    issues_data = _load_json(ISSUES_FILE)
    
    # Check if ID already exists
    if any(i['id'] == issue.id for i in issues_data):
        return JsonResponse({'error': 'Issue ID already exists'}, status=409)
    
    # Verify reporter exists
    reporters_data = _load_json(REPORTERS_FILE)
    if not any(r['id'] == issue.reporter_id for r in reporters_data):
        return JsonResponse({'error': 'Reporter not found'}, status=400)
    
    response_data = issue.to_dict()
    response_data['message'] = issue.describe()
    
    issues_data.append(response_data)
    _save_json(ISSUES_FILE, issues_data)
    
    return JsonResponse(response_data, status=201)
