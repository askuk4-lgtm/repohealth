# RepoScope — AI Repository Health Intelligence

A production-grade SaaS platform for analyzing GitHub repository health over time. Powered by advanced AI, it determines whether repo health is improving or degrading after commits and pull requests.

## 🚀 Features

### Core Intelligence
- **Health Scoring Engine** - Weighted metrics: complexity, maintainability, test coverage, coupling, security, technical debt
- **Commit Mining** - Analyze commit impact on repo health with precision
- **PR Predictions** - Simulate merge impact before deployment
- **Architecture Drift Detection** - Monitor coupling and architectural risks
- **Bus Factor Analysis** - Knowledge distribution and critical dependencies
- **AI Copilot** - Natural language engineering insights

### Platform Capabilities
- GitHub OAuth integration with webhook sync
- Multi-workspace & multi-project support
- Real-time health timeline visualization
- Dependency graph with risk indicators
- Technical debt tracking
- Security vulnerability scanning
- Team analytics & contribution patterns
- Export reports (PDF, JSON, CSV)
- Slack & email notifications
- Custom health scoring weights

## 📦 Tech Stack

### Frontend
- Next.js 15 with TypeScript
- TailwindCSS + ShadCN UI components
- Framer Motion for premium animations
- Zustand for state management
- React Query for data fetching
- D3.js & Recharts for visualizations
- React Flow for dependency graphs

### Backend
- FastAPI with Python 3.11+
- PostgreSQL for persistence
- Redis for caching & real-time updates
- GitPython for repository analysis
- Radon for code metrics
- Tree-sitter for AST analysis
- Celery for background jobs

### Deployment
- Docker containerization
- Vercel for frontend hosting
- Railway/Render for backend
- GitHub Actions for CI/CD

## 🏗️ Project Structure

```
reposcope/
├── apps/
│   ├── frontend/           # Next.js application
│   │   ├── app/           # App router pages
│   │   ├── components/    # React components
│   │   ├── lib/           # Utilities & API clients
│   │   ├── styles/        # Global styles
│   │   └── public/        # Static assets
│   └── backend/           # FastAPI application
│       ├── app/           # FastAPI setup
│       ├── models/        # Database models
│       ├── schemas/       # Pydantic schemas
│       ├── services/      # Business logic
│       ├── routes/        # API endpoints
│       ├── analysis/      # Health analysis engine
│       └── tasks/         # Celery tasks
├── packages/              # Shared packages
│   └── types/            # TypeScript types
├── docker/               # Docker configurations
├── docs/                 # Documentation
└── scripts/              # Utility scripts
```

## 🚀 Quick Start

### Prerequisites
- Node.js 18+
- Python 3.11+
- PostgreSQL 14+
- Redis 7+

### Development

```bash
# Install dependencies
npm install

# Start development environment
npm run dev

# Backend will run on http://localhost:8000
# Frontend will run on http://localhost:3000
```

### Environment Setup

Create `.env.local` in project root:

```bash
# Backend
DATABASE_URL=postgresql://user:password@localhost:5432/reposcope
REDIS_URL=redis://localhost:6379
GITHUB_CLIENT_ID=your_github_client_id
GITHUB_CLIENT_SECRET=your_github_client_secret
JWT_SECRET=your_jwt_secret_key
OPENAI_API_KEY=your_openai_api_key

# Frontend
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_GITHUB_CLIENT_ID=your_github_client_id
```

## 📊 Health Scoring Algorithm

Health Score = (w₁ × Test Coverage) + (w₂ × Maintainability) + (w₃ × Architecture) + (w₄ × Security) + (w₅ × Bus Factor)

Default Weights:
- Test Coverage: 30%
- Maintainability: 25%
- Architecture Quality: 20%
- Security: 15%
- Bus Factor: 10%

## 🔄 Core Services

### Health Analysis Engine
Analyzes repositories for:
- Cyclomatic complexity (Radon)
- Test coverage (pytest-cov)
- Code duplication
- Dependency coupling
- Security vulnerabilities
- Technical debt metrics

### Commit Intelligence
- Extracts changes from each commit
- Calculates health delta per commit
- Identifies problematic patterns
- Suggests fixes for degradation

### PR Predictions
- Simulates PR merge impact
- Predicts health changes
- Identifies risky patterns
- Suggests improvements

### AI Insights
- GPT-4 powered analysis
- Natural language explanations
- Actionable recommendations
- Risk categorization

## 📝 API Endpoints

### Health Endpoints
- `GET /api/v1/repos` - List all repositories
- `GET /api/v1/repos/{repo_id}/health` - Get repo health score
- `GET /api/v1/repos/{repo_id}/timeline` - Health timeline
- `POST /api/v1/repos/analyze` - Trigger health analysis

### Commit Endpoints
- `GET /api/v1/commits` - List commits with health impact
- `GET /api/v1/commits/{commit_sha}` - Commit details & analysis
- `POST /api/v1/commits/analyze` - Analyze single commit

### PR Endpoints
- `GET /api/v1/prs` - List pull requests
- `POST /api/v1/prs/simulate` - Simulate PR merge impact
- `GET /api/v1/prs/{pr_id}/prediction` - PR impact prediction

### Insights Endpoints
- `GET /api/v1/insights` - AI insights for repo
- `GET /api/v1/insights/critical` - Critical issues only
- `POST /api/v1/insights/regenerate` - Force regeneration

### Team Endpoints
- `GET /api/v1/team/contributors` - Contributor analytics
- `GET /api/v1/team/bus-factor` - Bus factor analysis
- `GET /api/v1/team/activity` - Activity over time

## 🔐 Security

- GitHub OAuth 2.0 for authentication
- JWT tokens for API access
- Row-level security for workspaces
- No storage of GitHub tokens (OAuth flow)
- HTTPS enforced in production
- Rate limiting on all endpoints
- Input validation & sanitization

## 🚢 Deployment

### Frontend (Vercel)
```bash
vercel deploy --prod
```

### Backend (Railway)
```bash
railway up
```

### Docker Compose (Local/Self-Hosted)
```bash
docker-compose up -d
```

## 📈 Monitoring

- Prometheus metrics exported
- DataDog integration ready
- Error tracking with Sentry
- Real-time logs with structured logging

## 🤝 Contributing

See [CONTRIBUTING.md](./docs/CONTRIBUTING.md)

## 📄 License

MIT License - see [LICENSE](./LICENSE) file

## 📞 Support

- **Docs**: [docs/](./docs/)
- **Issues**: GitHub Issues
- **Email**: support@reposcope.ai
