# Contributing Guide

## Development Setup

### 1. Clone Repository
```bash
git clone https://github.com/your-org/reposcope.git
cd reposcope
```

### 2. Install Dependencies

**Backend:**
```bash
cd apps/backend
python -m venv venv
source venv/bin/activate  # or `venv\Scripts\activate` on Windows
pip install -r requirements.txt
```

**Frontend:**
```bash
cd apps/frontend
npm install
```

### 3. Configure Environment
```bash
cp .env.example .env.local
# Edit .env.local with your credentials
```

### 4. Start Development Services
```bash
docker-compose up postgres redis -d
cd apps/backend
uvicorn main:app --reload
# In another terminal
cd apps/frontend
npm run dev
```

## Code Standards

### Python (Backend)
- Use type hints
- Follow PEP 8 with Black formatter
- Test coverage > 80%
- Docstrings for all functions

```bash
# Format code
black apps/backend

# Type checking
mypy apps/backend

# Linting
pylint apps/backend
```

### TypeScript (Frontend)
- Strict mode enabled
- ESLint + Prettier
- Test coverage > 70%

```bash
# Format code
npm run format

# Type check
npm run typecheck

# Lint
npm run lint
```

## Git Workflow

1. Create feature branch
```bash
git checkout -b feature/your-feature
```

2. Make changes and commit
```bash
git add .
git commit -m "feat: describe your changes"
```

3. Push and create PR
```bash
git push origin feature/your-feature
```

4. PR must pass:
   - All tests
   - Linting checks
   - Code review

## Testing

### Backend Tests
```bash
cd apps/backend
pytest tests/ -v --cov=app
```

### Frontend Tests
```bash
cd apps/frontend
npm test
```

## Commit Messages

Follow Conventional Commits:
```
<type>(<scope>): <subject>

<body>

<footer>
```

Types: `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`

Example:
```
feat(health-scoring): add bus factor calculation

Implement bus factor analysis to detect knowledge concentration.
Adds MetricsExtractor.calculate_bus_factor() method.

Closes #123
```

## Pull Request Process

1. Update documentation if needed
2. Add/update tests
3. Update CHANGELOG.md
4. Ensure CI passes
5. Request review from maintainers
6. Address feedback
7. Merge when approved

## Architecture Decisions

- Document in `docs/DECISIONS.md`
- Discuss tradeoffs
- Include examples
- Link to relevant issues

## Release Process

1. Update version in `package.json` and `pyproject.toml`
2. Update CHANGELOG.md
3. Create release branch
4. Tag release: `git tag v1.0.0`
5. Push tag: `git push origin v1.0.0`
6. Deploy to production

## Questions?

- **Docs**: Check [documentation](./README.md)
- **Issues**: Create GitHub issue
- **Discussions**: Use GitHub Discussions
- **Email**: support@reposcope.ai
