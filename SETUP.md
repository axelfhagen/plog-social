# Plog Setup Guide

Complete setup instructions for running Plog locally.

## Prerequisites

Before you begin, ensure you have:

- **Python 3.10 or higher**
  ```bash
  python --version
  ```

- **Node.js 18 or higher**
  ```bash
  node --version
  ```

- **PostgreSQL 14 or higher**
  ```bash
  postgres --version
  ```

- **Git**
  ```bash
  git --version
  ```

## Initial Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
cd plog-website
```

### 2. PostgreSQL Database

Create a new database:

```bash
# Using psql
psql postgres
CREATE DATABASE plog;
\q

# Or using createdb command
createdb plog
```

For a fresh PostgreSQL installation:

```bash
# macOS
brew install postgresql@14
brew services start postgresql@14

# Ubuntu/Debian
sudo apt install postgresql postgresql-contrib
sudo systemctl start postgresql

# Create a user (if needed)
createuser -s postgres
```

### 3. Backend Setup

Navigate to backend directory:

```bash
cd backend
```

Create virtual environment:

```bash
python -m venv venv
```

Activate virtual environment:

```bash
# macOS/Linux
source venv/bin/activate

# Windows
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create `.env` file:

```bash
cp .env.example .env
```

Edit `.env` with your settings:

```env
DATABASE_URL=postgres://postgres:password@localhost:5432/plog
SECRET_KEY=your-secret-key-change-this
ENVIRONMENT=development
FRONTEND_URL=http://localhost:3000

SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-app-password
SMTP_FROM=noreply@plog.app

MAGIC_LINK_EXPIRY_MINUTES=15
```

Initialize database:

```bash
aerich init-db
```

Start the backend:

```bash
uvicorn main:app --reload
```

Backend will run on http://localhost:8000

### 4. Frontend Setup

Open a new terminal, navigate to frontend:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Create `.env.local`:

```bash
cp .env.local.example .env.local
```

Content should be:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

Start the frontend:

```bash
npm run dev
```

Frontend will run on http://localhost:3000

## Email Configuration

For the magic link authentication to work, you need to configure SMTP.

### Gmail Setup

1. Enable 2-factor authentication on your Google account
2. Go to https://myaccount.google.com/apppasswords
3. Generate a new app password
4. Use this password in your `.env` file as `SMTP_PASSWORD`

### Other Email Providers

For other providers, update these in `.env`:
- `SMTP_HOST`: Your SMTP server
- `SMTP_PORT`: Usually 587 for TLS or 465 for SSL
- `SMTP_USER`: Your email username
- `SMTP_PASSWORD`: Your email password

### Development Without Email

For testing without email, you can:
1. Use a service like Mailtrap (https://mailtrap.io/)
2. Check backend logs for the magic link URL
3. Manually copy the token from the database

## Verification

### Backend Health Check

```bash
curl http://localhost:8000/health
```

Expected response:
```json
{"status": "healthy"}
```

### API Documentation

Visit http://localhost:8000/docs to see interactive API documentation.

### Frontend

Open http://localhost:3000 and you should see the Plog login page.

## Testing the Flow

1. **Request Magic Link**
   - Go to http://localhost:3000
   - Enter your email
   - Click "Send innloggingslenke"

2. **Check Email**
   - Open your email inbox
   - Click the magic link

3. **Complete Signup**
   - Enter a username (lowercase, numbers, underscore only)
   - Optionally enter your full name
   - Click "Opprett bruker"

4. **View Feed**
   - You should be redirected to the feed
   - Currently shows a placeholder

## Running Tests

### Backend Tests

```bash
cd backend
pytest
```

For coverage report:

```bash
pytest --cov=. --cov-report=html
open htmlcov/index.html
```

## Troubleshooting

### Database Connection Error

```
Could not connect to database
```

**Solution:**
- Ensure PostgreSQL is running: `brew services list` (macOS)
- Check database exists: `psql -l | grep plog`
- Verify `DATABASE_URL` in `.env`

### Email Not Sending

```
Failed to send email
```

**Solution:**
- Check SMTP credentials in `.env`
- For Gmail, ensure app password is used (not regular password)
- Check backend logs for detailed error

### Port Already in Use

```
Address already in use
```

**Solution:**
```bash
# Find process using port 8000
lsof -i :8000
# Kill the process
kill -9 <PID>
```

### Module Not Found (Python)

```
ModuleNotFoundError: No module named 'X'
```

**Solution:**
```bash
# Ensure virtual environment is activated
source venv/bin/activate
# Reinstall dependencies
pip install -r requirements.txt
```

### Frontend Build Errors

```
Module not found: Can't resolve '@/...'
```

**Solution:**
```bash
# Clear node modules and reinstall
rm -rf node_modules
npm install
```

## Development Workflow

1. **Start Backend**
   ```bash
   cd backend
   source venv/bin/activate
   uvicorn main:app --reload
   ```

2. **Start Frontend** (new terminal)
   ```bash
   cd frontend
   npm run dev
   ```

3. **Make Changes**
   - Backend: Changes auto-reload with `--reload` flag
   - Frontend: Changes auto-reload with Next.js Fast Refresh

4. **Run Tests**
   ```bash
   cd backend
   pytest
   ```

## Next Steps

After completing Step 1 setup, you can proceed to:
- **Step 2**: Posts & Feed
- **Step 3**: Friend System
- **Step 4**: User Search & Profile
- **Step 5**: Polishing & Deployment

Check the main `README.md` for the full development plan.

## Getting Help

- Backend API docs: http://localhost:8000/docs
- Check `backend/README.md` for backend details
- Check `frontend/README.md` for frontend details
- Review error logs in terminal output
