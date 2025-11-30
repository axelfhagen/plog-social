# Plog Quick Reference

A quick reference guide for common development tasks.

## Getting Started

```bash
# Setup everything
./scripts/setup.sh

# Start development (both backend and frontend)
./scripts/dev.sh

# Or start separately:
# Terminal 1
cd backend && source venv/bin/activate && uvicorn main:app --reload

# Terminal 2
cd frontend && npm run dev
```

## Common Commands

### Backend

```bash
# Activate virtual environment
cd backend
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Install dependencies
pip install -r requirements.txt

# Run server
uvicorn main:app --reload

# Run tests
pytest

# Create migration
aerich migrate --name "description"

# Apply migrations
aerich upgrade

# Python shell with models
python -c "from tortoise import Tortoise; import asyncio; asyncio.run(Tortoise.init(...))"
```

### Frontend

```bash
cd frontend

# Install dependencies
npm install

# Run development server
npm run dev

# Build for production
npm run build

# Start production server
npm start

# Type check
npx tsc --noEmit

# Lint
npm run lint
```

### Database

```bash
# Create database
createdb plog

# Drop database
dropdb plog

# Connect to database
psql plog

# List tables
\dt

# Describe table
\d users

# Run SQL
psql plog -c "SELECT * FROM users;"
```

## File Locations

### Backend

```
backend/
├── main.py                    # FastAPI app entry
├── config.py                  # Settings
├── models.py                  # Database models
├── routes/auth.py            # Auth endpoints
├── utils/auth.py             # Auth helpers
├── utils/email.py            # Email functions
└── tests/test_auth.py        # Auth tests
```

### Frontend

```
frontend/src/
├── app/page.tsx              # Home/login
├── app/auth/verify/page.tsx  # Magic link verify
├── app/feed/page.tsx         # Main feed
├── components/Header.tsx     # Navigation
└── lib/api.ts                # API client
```

## API Endpoints

### Authentication

```
POST   /auth/request-magic-link    Request magic link
POST   /auth/verify                Verify existing user
POST   /auth/signup                Complete signup
GET    /auth/me                    Get current user
POST   /auth/logout                Logout
```

### Testing APIs

```bash
# Request magic link
curl -X POST http://localhost:8000/auth/request-magic-link \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com"}'

# Get current user (with token)
curl -X GET http://localhost:8000/auth/me \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

## Database Models

### User
```python
id: int
email: str (unique)
username: str (unique)
full_name: str (optional)
bio: str (optional)
created_at: datetime
is_active: bool
```

### MagicLink
```python
id: int
email: str
token: str (unique)
created_at: datetime
expires_at: datetime
used: bool
```

### Session
```python
id: int
user_id: int (FK)
token: str (unique)
created_at: datetime
expires_at: datetime
is_active: bool
```

## Environment Variables

### Backend (.env)
```env
DATABASE_URL=postgres://user:pass@localhost:5432/plog
SECRET_KEY=your-secret-key
ENVIRONMENT=development
FRONTEND_URL=http://localhost:3000
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-app-password
SMTP_FROM=noreply@plog.app
MAGIC_LINK_EXPIRY_MINUTES=15
```

### Frontend (.env.local)
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## Code Snippets

### Backend: Protected Route
```python
from fastapi import APIRouter, Depends
from models import User
from utils.auth import get_current_user

router = APIRouter()

@router.get("/protected")
async def protected_route(current_user: User = Depends(get_current_user)):
    return {"user": current_user.username}
```

### Frontend: Protected Page
```typescript
"use client";
import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { api } from "@/lib/api";

export default function ProtectedPage() {
  const [user, setUser] = useState(null);
  const router = useRouter();

  useEffect(() => {
    api.getMe()
      .then(setUser)
      .catch(() => router.push("/"));
  }, []);

  if (!user) return <div>Loading...</div>;
  return <div>Hello {user.username}</div>;
}
```

### API Client Usage
```typescript
// Request magic link
await api.requestMagicLink("user@example.com");

// Verify and login
const { token, user } = await api.verifyMagicLink(magicToken);

// Signup
const { token, user } = await api.signup(magicToken, "username", "Full Name");

// Get current user
const user = await api.getMe();

// Logout
await api.logout();
```

## Troubleshooting

### Backend won't start
- Check if PostgreSQL is running: `pg_isalive`
- Check if port 8000 is free: `lsof -i :8000`
- Verify .env file exists and is correct
- Check virtual environment is activated

### Frontend won't start
- Check if port 3000 is free: `lsof -i :3000`
- Clear cache: `rm -rf .next node_modules && npm install`
- Verify .env.local exists

### Database connection error
- Verify PostgreSQL is running: `brew services list` (macOS)
- Check DATABASE_URL in .env
- Try connecting manually: `psql plog`

### Email not sending
- Verify SMTP credentials
- For Gmail: use app password, not regular password
- Check backend logs for detailed errors

### Import errors (Python)
- Ensure virtual environment is activated
- Reinstall dependencies: `pip install -r requirements.txt`

### Type errors (TypeScript)
- Run type check: `npx tsc --noEmit`
- Check imports are correct
- Ensure types are defined

## Useful Commands

```bash
# Find what's using a port
lsof -i :8000

# Kill a process
kill -9 <PID>

# View backend logs
tail -f backend/app.log

# Watch database queries
psql plog -c "SELECT * FROM pg_stat_activity;"

# Count users
psql plog -c "SELECT COUNT(*) FROM users;"

# Find magic links
psql plog -c "SELECT * FROM magic_links WHERE used = false;"

# List active sessions
psql plog -c "SELECT * FROM sessions WHERE is_active = true;"
```

## Git Workflow

```bash
# Create feature branch
git checkout -b feature/my-feature

# Make changes and commit
git add .
git commit -m "Add my feature"

# Push to remote
git push origin feature/my-feature

# Create pull request on GitHub
```

## Testing

```bash
# Run all backend tests
cd backend && pytest

# Run specific test file
pytest tests/test_auth.py

# Run specific test
pytest tests/test_auth.py::TestAuth::test_signup_flow

# Run with coverage
pytest --cov=. --cov-report=html

# View coverage
open htmlcov/index.html
```

## Documentation Links

- [README](README.md) - Project overview
- [SETUP](SETUP.md) - Detailed setup guide
- [ARCHITECTURE](ARCHITECTURE.md) - Technical architecture
- [CONTRIBUTING](CONTRIBUTING.md) - Contribution guidelines
- [STATUS](STATUS.md) - Development status
- [CHANGELOG](CHANGELOG.md) - Version history

## URLs

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Need Help?

1. Check this guide
2. Review the full documentation
3. Search existing GitHub issues
4. Create a new issue with details

---

Keep this file handy for quick reference during development!
