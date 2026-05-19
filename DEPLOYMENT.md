# Deployment Guide

## Prerequisites
- Node.js 18+
- Python 3.11+
- PostgreSQL 14+
- Redis 7+
- Docker & Docker Compose

## Local Development

### 1. Setup Environment
```bash
cp .env.example .env.local
# Edit .env.local with your credentials
```

### 2. Install Dependencies
```bash
# Backend
cd apps/backend
pip install -r requirements.txt

# Frontend
cd ../frontend
npm install
```

### 3. Start Services
```bash
# Terminal 1: PostgreSQL & Redis
docker-compose up postgres redis

# Terminal 2: FastAPI Backend
cd apps/backend
uvicorn main:app --reload --port 8000

# Terminal 3: Celery Worker
celery -A app.services.background_jobs.celery_app worker -l info

# Terminal 4: Next.js Frontend
cd apps/frontend
npm run dev
```

Access:
- Frontend: http://localhost:3000
- Backend: http://localhost:8000
- Docs: http://localhost:8000/docs

## Production Deployment

### Docker Compose (Self-Hosted)
```bash
docker-compose up -d
```

### Vercel (Frontend)
```bash
cd apps/frontend
vercel deploy --prod
```

### Railway (Backend)
```bash
cd apps/backend
railway up
```

### Environment Variables
See `.env.example` for all required variables.

## Database Migrations
```bash
# Inside backend container
python -c "from app.database import init_db; import asyncio; asyncio.run(init_db())"
```

## Monitoring

### Logs
```bash
docker-compose logs -f backend
docker-compose logs -f frontend
docker-compose logs -f celery-worker
```

### Health Checks
- Backend: `http://localhost:8000/health`
- Database: `docker-compose exec postgres pg_isready`
- Redis: `docker-compose exec redis redis-cli ping`

## Performance Tips

1. **Database**: Enable connection pooling in production
2. **Redis**: Use persistence for reliability
3. **Frontend**: Enable caching, use CDN
4. **Backend**: Use async/await, optimize queries
5. **Monitoring**: Set up error tracking with Sentry

## Security

- Change JWT_SECRET in production
- Use HTTPS in production
- Enable CORS properly
- Validate all inputs
- Use environment variables for secrets
- Enable rate limiting
- Set up DDoS protection

## Troubleshooting

### Backend won't start
- Check database connection: `psql -c "select 1"`
- Check Redis: `redis-cli ping`
- Check logs: `docker-compose logs backend`

### Frontend won't load
- Check API URL in .env.local
- Clear browser cache
- Check network tab in DevTools

### Celery tasks not running
- Check Redis: `redis-cli keys "*"`
- Check Celery worker logs
- Restart worker: `docker-compose restart celery-worker`

## Support

For issues and questions:
1. Check logs
2. Review documentation
3. Open an issue on GitHub
