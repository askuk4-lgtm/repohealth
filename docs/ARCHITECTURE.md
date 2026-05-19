# Architecture Overview

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Frontend (Next.js 15)                    │
│   ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│   │  Dashboard   │  │   Charts     │  │ Components   │     │
│   │  Pages       │  │   (Recharts) │  │ (ShadCN UI)  │     │
│   └──────────────┘  └──────────────┘  └──────────────┘     │
└──────────────────────────────────────────────────────────────┘
                            │
                      API Client (Axios)
                            │
┌──────────────────────────────────────────────────────────────┐
│                 API Gateway / Load Balancer                  │
└──────────────────────────────────────────────────────────────┘
                            │
┌──────────────────────────────────────────────────────────────┐
│                  Backend (FastAPI / Python)                  │
│  ┌─────────────────────────────────────────────────────┐   │
│  │           API Routes & Controllers                 │   │
│  │  ├─ Health Scoring Engine                         │   │
│  │  ├─ Commit Analysis                               │   │
│  │  ├─ Repository Management                         │   │
│  │  ├─ AI Insights Generation                        │   │
│  │  ├─ PR Prediction                                 │   │
│  │  └─ Team Analytics                                │   │
│  └─────────────────────────────────────────────────────┘   │
└──────────────────────────────────────────────────────────────┘
        │                   │                    │
    ┌───▼────┐          ┌───▼────┐         ┌────▼────┐
    │Database │          │Cache   │         │Message  │
    │PostgreSQL           │Redis   │         │Broker   │
    │         │          │        │         │Redis    │
    └────────┘          └────────┘         └─────────┘
                            │
                      ┌─────▼──────┐
                      │Celery Tasks│
                      │Analysis    │
                      └────────────┘
```

## Data Flow

### 1. Repository Health Calculation

```
GitHub Repository
    │
    ▼
[GitPython] Clone & Extract Commits
    │
    ▼
[Radon Analysis] Complexity, Maintainability
    │
    ▼
[Code Metrics] Coverage, Security, Architecture
    │
    ▼
[Health Scoring Engine] Weighted Calculation
    │
    ├─ Test Coverage (30%)
    ├─ Maintainability (25%)
    ├─ Architecture (20%)
    ├─ Security (15%)
    └─ Bus Factor (10%)
    │
    ▼
[Database] Store Score & Timeline
    │
    ▼
[Frontend] Display Dashboard
```

### 2. Commit Analysis Pipeline

```
GitHub Webhook (Push Event)
    │
    ▼
[Webhook Handler] Receive Event
    │
    ▼
[Celery Task] Queue Analysis
    │
    ▼
[CommitAnalyzer] Extract Changes
    ├─ Additions/Deletions
    ├─ File Changes
    ├─ Complexity Delta
    └─ Coverage Delta
    │
    ▼
[HealthScoringEngine] Calculate Impact
    │
    ▼
[AI Insights] GPT-4 Analysis
    │
    ▼
[Database] Store Results
    │
    ▼
[Notifications] Email/Slack Alerts
```

### 3. AI Insights Generation

```
Repository Data
    │
    ├─ Health Metrics
    ├─ Recent Commits
    ├─ Contributor Stats
    └─ Architecture Info
    │
    ▼
[Context Preparation] Format for AI
    │
    ▼
[GPT-4 API] Analyze & Generate
    │
    ├─ Critical Issues
    ├─ Warnings
    ├─ Opportunities
    └─ Positive Trends
    │
    ▼
[Database] Store Insights
    │
    ▼
[Frontend] Display in Dashboard
```

## Key Components

### Health Scoring Engine
- Calculates weighted health score (0-100)
- Metrics: complexity, maintainability, coverage, security, bus factor
- Customizable weights per workspace
- Tracks health over time

### Commit Analyzer
- Extracts changes from each commit
- Detects risky patterns
- Calculates health impact
- Identifies correlations

### AI Insights Engine
- GPT-4 powered analysis
- Natural language explanations
- Actionable recommendations
- Risk categorization

### Repository Monitor
- Tracks repository metrics
- Detects architecture drift
- Monitors dependencies
- Identifies technical debt

## Database Schema

### Core Tables
- `users` - User accounts & auth
- `workspaces` - Multi-tenant support
- `repositories` - Connected repos
- `commits` - Commit history
- `health_timeline` - Score history
- `insights` - AI insights
- `pull_requests` - PR tracking

### Relationships
```
User (1) ──→ (many) Workspace
Workspace (1) ──→ (many) Repository
Repository (1) ──→ (many) Commit
Repository (1) ──→ (many) HealthTimeline
Repository (1) ──→ (many) Insight
```

## Deployment Topology

### Local Development
```
Developer Machine
├─ Docker (PostgreSQL, Redis)
├─ FastAPI (uvicorn)
├─ Celery Worker
└─ Next.js Dev Server
```

### Production (Multi-region)
```
Region 1 (US East)          Region 2 (EU)
├─ Frontend (Vercel)        ├─ Frontend (Vercel)
├─ Backend (Railway)        ├─ Backend (Railway)
├─ Database (PostgreSQL)    ├─ Database (PostgreSQL)
└─ Cache (Redis)            └─ Cache (Redis)
    │                           │
    └───────────────────────────┘
           Global Database Sync
```

## Performance Considerations

### Caching Strategy
- Health scores: 5 minute TTL
- Repository metadata: 1 hour TTL
- Insights: 30 minute TTL
- Commit history: 1 hour TTL

### Database Optimization
- Connection pooling
- Index on frequently queried columns
- Partition by date for historical data
- Archive old records

### Background Jobs
- Async health calculation
- Batched webhook processing
- Scheduled insight generation
- Report generation

## Security Measures

1. **Authentication**: GitHub OAuth 2.0
2. **Authorization**: JWT tokens + workspace scoping
3. **Data**: Encryption at rest and in transit
4. **API**: Rate limiting, input validation
5. **CI/CD**: Automated security scanning
