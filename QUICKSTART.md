# Quick Start Guide

## 5-Minute Setup

### Prerequisites
- Docker & Docker Compose
- Node.js 18+
- Python 3.11+

### Start Local Development

```bash
# 1. Clone and navigate
git clone https://github.com/your-org/reposcope.git
cd reposcope

# 2. Setup environment
cp .env.example .env.local
# Edit .env.local with GitHub OAuth credentials

# 3. Start all services
docker-compose up -d

# 4. Access the app
# Frontend: http://localhost:3000
# Backend:  http://localhost:8000
# Docs:     http://localhost:8000/docs
```

## First Steps

### 1. Connect Your First Repository

1. Navigate to http://localhost:3000
2. Click "Add Repository"
3. Enter GitHub URL: `https://github.com/owner/repo`
4. Click "Connect Repository"
5. Wait for analysis to complete (1-5 minutes)

### 2. View Repository Health

1. Go to Overview page
2. See health score and timeline
3. Check AI insights
4. Review commit impact analysis

### 3. Set Up GitHub Webhooks (Optional)

To get real-time updates on commits and PRs:

1. Go to Repository Settings → Webhooks
2. Add webhook with URL: `https://your-domain/api/v1/webhooks/github`
3. Select events: Push, Pull Request
4. Content type: JSON

### 4. Configure Your Workspace

1. Go to Settings
2. Adjust health score weights (optional)
3. Enable notifications (email/Slack)
4. Set analysis frequency

## Common Tasks

### Analyze a Specific Commit
```bash
curl http://localhost:8000/api/v1/commits/abc123def
```

### Get Health Score Trend
```bash
curl http://localhost:8000/api/v1/repos/repo-id/health/timeline?period=90d
```

### Generate AI Insights
```bash
curl -X POST http://localhost:8000/api/v1/repos/repo-id/insights/regenerate
```

### Simulate PR Impact
```bash
curl -X POST http://localhost:8000/api/v1/repos/repo-id/prs/predict \
  -H "Content-Type: application/json" \
  -d '{
    "branch": "feature/new-api",
    "base_branch": "main",
    "title": "Add GraphQL support"
  }'
```

## Troubleshooting

### Backend won't start
```bash
# Check logs
docker-compose logs backend

# Check database connection
docker-compose exec postgres psql -U reposcope -c "SELECT 1"
```

### Frontend won't load
```bash
# Check API connection
curl http://localhost:8000/health

# Clear browser cache
# Ctrl+Shift+Delete (or Cmd+Shift+Delete on Mac)
```

### Analysis stuck
```bash
# Check Celery worker
docker-compose logs celery-worker

# Restart worker
docker-compose restart celery-worker
```

## Next Steps

1. **Connect multiple repositories** - Monitor your entire codebase
2. **Set up webhooks** - Get real-time analysis
3. **Configure alerts** - Slack/email notifications
4. **Generate reports** - Schedule weekly/monthly reports
5. **Team onboarding** - Invite team members

## Documentation

- **Full API Documentation**: [docs/API.md](./docs/API.md)
- **Architecture Overview**: [docs/ARCHITECTURE.md](./docs/ARCHITECTURE.md)
- **Deployment Guide**: [DEPLOYMENT.md](./DEPLOYMENT.md)
- **Contributing**: [docs/CONTRIBUTING.md](./docs/CONTRIBUTING.md)

## Support

- **Issues**: GitHub Issues
- **Discussions**: GitHub Discussions
- **Email**: support@reposcope.ai
- **Slack**: Join community Slack

## Features Demo

### 1. Health Scoring (Demo Mode)
```
Repository Health Score: 78/100

Components:
├─ Test Coverage: 82% (↑ 3.2%)
├─ Maintainability: 78 (↑ 2.4%)
├─ Architecture: 75 (→ stable)
├─ Security: 85 (↑ 1.1%)
└─ Bus Factor: 65 (→ stable)

Status: Healthy & Improving ✅
```

### 2. Recent Commits
```
[+6.8 pts] refactor: auth middleware extraction (Sarah Chen, 2h ago)
[+2.1 pts] feat: Redis rate limiting (Marcus Dev, 5h ago)
[-1.8 pts] fix: DB connection pool (Alex K., 1d ago)
```

### 3. AI Insights
```
🔴 Critical: Bus factor risk in auth-service
   78% of commits from Sarah Chen. Recommend knowledge transfer.

⚠️ Warning: Complexity spike in data pipeline
   CC increased 34% in 2 weeks. Review refactoring opportunities.

💡 Opportunity: Test coverage gap in payments
   Payment module: 23% coverage. 3 paths untested.

✅ Positive: Architecture improving
   Coupling score ↓ 18% after middleware refactor.
```

## Architecture Quick Reference

```
Frontend (Next.js)
    ↓
API Gateway
    ↓
Backend (FastAPI)
    ├─ Health Scoring
    ├─ AI Insights
    └─ Webhook Processing
    ↓
Database (PostgreSQL)
    ↓
Cache (Redis)
    ↓
Background Jobs (Celery)
```

## Key Metrics

- **Response Time**: < 200ms for health scores
- **Analysis Time**: 1-5 minutes for full repo analysis
- **Uptime**: 99.9% SLA
- **API Rate Limit**: 10k requests/hour (Pro)

---

Ready to get started? Follow the 5-minute setup above! 🚀
