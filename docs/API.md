# API Documentation

## Base URL
`http://localhost:8000/api/v1`

## Authentication
All endpoints (except `/health` and auth endpoints) require a valid JWT token in the `Authorization` header:
```
Authorization: Bearer <your_jwt_token>
```

## Health Endpoints

### Get Repository Health Score
**GET** `/repos/{repo_id}/health`

Returns the current health score and component metrics.

Response:
```json
{
  "repository_id": "repo-123",
  "score": 78.5,
  "status": "healthy",
  "updated_at": "2024-01-15T10:30:00Z",
  "test_coverage": 82.5,
  "maintainability": 78.0,
  "architecture": 75.0,
  "security": 85.0,
  "bus_factor_score": 65.0,
  "week_delta": 2.3,
  "month_delta": 5.7
}
```

### Get Health Timeline
**GET** `/repos/{repo_id}/health/timeline?period=30d`

Query Parameters:
- `period`: `30d`, `90d`, or `all` (default: `30d`)

Response:
```json
{
  "repository_id": "repo-123",
  "period": "30d",
  "entries": [
    {"timestamp": "2024-01-01T00:00:00Z", "score": 72.0},
    {"timestamp": "2024-01-02T00:00:00Z", "score": 73.5}
  ],
  "current_score": 78.5,
  "average_score": 75.2,
  "trend": "up"
}
```

### Recalculate Health
**POST** `/repos/{repo_id}/health/recalculate`

Triggers an async health calculation job.

Response:
```json
{
  "status": "queued",
  "message": "Health recalculation queued for api-gateway",
  "repository_id": "repo-123"
}
```

## Repository Endpoints

### List Repositories
**GET** `/repos?workspace_id=ws-123&status=healthy&skip=0&limit=10`

Query Parameters:
- `workspace_id`: Filter by workspace
- `status`: Filter by status (`healthy`, `warning`, `critical`)
- `skip`: Pagination offset
- `limit`: Page size (max 100)

Response:
```json
[
  {
    "id": "repo-123",
    "name": "api-gateway",
    "owner": "acme-corp",
    "current_health_score": 78.5,
    "health_status": "healthy",
    "test_coverage": 82.5,
    "maintainability_index": 78.0,
    "complexity_score": 75.0,
    "security_score": 85.0,
    "bus_factor": 3,
    "total_commits": 1847,
    "contributors_count": 12,
    "stars_count": 847,
    "created_at": "2023-01-15T10:30:00Z"
  }
]
```

### Get Repository Details
**GET** `/repos/{repo_id}`

### Create Repository
**POST** `/repos?workspace_id=ws-123`

Request Body:
```json
{
  "github_url": "https://github.com/acme-corp/api-gateway",
  "name": "api-gateway",
  "description": "Core API gateway service"
}
```

### Update Repository
**PATCH** `/repos/{repo_id}`

Request Body:
```json
{
  "description": "Updated description",
  "is_active": true
}
```

### Delete Repository
**DELETE** `/repos/{repo_id}`

## Commit Endpoints

### List Commits
**GET** `/commits?repo_id=repo-123&skip=0&limit=50`

Query Parameters:
- `repo_id`: Repository ID (required)
- `skip`: Pagination offset
- `limit`: Page size

Response:
```json
{
  "items": [
    {
      "sha": "a1b2c3d4",
      "message": "refactor: extract auth middleware",
      "author_name": "Sarah Chen",
      "author_email": "sarah@example.com",
      "commit_date": "2024-01-15T10:30:00Z",
      "health_delta": 2.3,
      "health_direction": "positive",
      "files_changed": 8,
      "additions": 234,
      "deletions": 178,
      "complexity_delta": -12,
      "coverage_delta": 3,
      "ai_summary": "Improved code organization..."
    }
  ],
  "total": 1847,
  "page": 1,
  "per_page": 50
}
```

### Get Commit Details
**GET** `/commits/{commit_sha}`

### Get Top Impact Commits
**GET** `/commits/top-impact?repo_id=repo-123&limit=10`

## Insights Endpoints

### Get Insights
**GET** `/repos/{repo_id}/insights`

Response:
```json
{
  "critical": [
    {
      "id": "insight-1",
      "insight_type": "critical",
      "title": "Bus factor risk detected",
      "description": "78% of commits from single contributor",
      "recommendation": "Schedule knowledge transfer sessions",
      "priority": 10,
      "created_at": "2024-01-15T10:30:00Z"
    }
  ],
  "warning": [...],
  "opportunity": [...],
  "positive": [...]
}
```

### Regenerate Insights
**POST** `/repos/{repo_id}/insights/regenerate`

Queues AI insight generation.

## PR Prediction Endpoints

### Predict PR Impact
**POST** `/repos/{repo_id}/prs/predict`

Request Body:
```json
{
  "branch": "feature/new-endpoint",
  "base_branch": "main",
  "title": "Add GraphQL federation",
  "description": "Implements federation..."
}
```

Response:
```json
{
  "repository_id": "repo-123",
  "branch": "feature/new-endpoint",
  "predicted_health_delta": -2.3,
  "risk_level": "high",
  "risk_factors": [
    {
      "factor": "No tests added",
      "severity": "high",
      "description": "PR adds 234 lines with 0 test coverage"
    }
  ],
  "merge_safe": false,
  "recommendation": "Add tests before merge"
}
```

## Team Analytics Endpoints

### Get Team Analytics
**GET** `/repos/{repo_id}/team`

Response:
```json
{
  "repository_id": "repo-123",
  "total_contributors": 12,
  "top_contributors": [
    {
      "name": "Sarah Chen",
      "email": "sarah@example.com",
      "commits": 312,
      "percentage": 16.8,
      "avatar_url": "https://avatars.example.com/sarah.jpg"
    }
  ],
  "bus_factor_analysis": {
    "repository_id": "repo-123",
    "bus_factor": 3,
    "risk_level": "moderate",
    "top_contributors": ["Sarah Chen", "Marcus Dev", "Priya M."]
  },
  "avg_commits_per_contributor": 42.5
}
```

## Error Responses

All errors follow this format:

```json
{
  "error": "Error message",
  "detail": "Additional details",
  "timestamp": "2024-01-15T10:30:00Z"
}
```

Common status codes:
- `400`: Bad request (validation error)
- `401`: Unauthorized (missing/invalid token)
- `403`: Forbidden (insufficient permissions)
- `404`: Not found
- `429`: Too many requests (rate limited)
- `500`: Internal server error

## Rate Limiting

- Free tier: 100 requests/hour
- Pro tier: 10,000 requests/hour
- Enterprise: Unlimited

Rate limit headers:
- `X-RateLimit-Limit`: Requests per hour
- `X-RateLimit-Remaining`: Requests remaining
- `X-RateLimit-Reset`: Unix timestamp when limit resets

## Webhooks

### GitHub Push Event
Automatically analyzes repository when code is pushed.

### GitHub PR Event
Analyzes and predicts impact when PR is opened or updated.

Configure webhooks in repository settings or via API.
