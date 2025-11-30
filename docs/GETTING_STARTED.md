# Getting Started with Plog Development

Welcome to Plog! This guide will help you get up and running quickly.

## 📋 Prerequisites

Before you begin, make sure you have:

- **Python 3.10+** - Check with `python3 --version`
- **Node.js 18+** - Check with `node --version`
- **PostgreSQL 14+** - Check with `postgres --version`
- **Git** - Check with `git --version`
- A code editor (VS Code, PyCharm, etc.)
- A terminal/command line interface

### Installing Prerequisites

**macOS** (using Homebrew):
```bash
brew install python@3.11 node postgresql@14
brew services start postgresql@14
```

**Ubuntu/Debian**:
```bash
sudo apt update
sudo apt install python3.11 nodejs npm postgresql
sudo systemctl start postgresql
```

**Windows**:
- Download Python from python.org
- Download Node.js from nodejs.org
- Download PostgreSQL from postgresql.org

## 🚀 Quick Setup (5 minutes)

### 1. Clone the Repository

```bash
git clone <repository-url>
cd plog-website
```

### 2. Run Setup Script

The easiest way to get started:

```bash
./scripts/setup.sh
```

This script will:
- ✅ Check prerequisites
- ✅ Create PostgreSQL database
- ✅ Set up Python virtual environment
- ✅ Install backend dependencies
- ✅ Create configuration files
- ✅ Run database migrations
- ✅ Install frontend dependencies

### 3. Configure Email (Important!)

Edit `backend/.env` and add your SMTP credentials:

```env
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-app-password
```

**For Gmail:**
1. Enable 2-factor authentication
2. Go to https://myaccount.google.com/apppasswords
3. Generate an app password
4. Use that password in `SMTP_PASSWORD`

**Without Email (Testing):**
You can still test by checking backend logs for magic link URLs.

### 4. Start Development

```bash
./scripts/dev.sh
```

This starts both backend and frontend in a split-terminal view.

**Or start manually:**

```bash
# Terminal 1 - Backend
cd backend
source venv/bin/activate
uvicorn main:app --reload

# Terminal 2 - Frontend
cd frontend
npm run dev
```

### 5. Open in Browser

Go to http://localhost:3000 and you should see the Plog login page!

## ✅ Verify Everything Works

### Test the Authentication Flow

1. **Request Magic Link**
   - Go to http://localhost:3000
   - Enter your email address
   - Click "Send innloggingslenke"
   - You should see "Sjekk e-posten din"

2. **Check Email**
   - Open your email inbox
   - Look for email from Plog
   - Click the magic link

3. **Complete Signup**
   - You'll see a signup form
   - Enter a username (lowercase, numbers, underscores)
   - Optionally enter your full name
   - Click "Opprett bruker"

4. **Access Feed**
   - You should be redirected to `/feed`
   - See a welcome message
   - Your username in the header

5. **Test Logout**
   - Click "Logg ut" in header
   - You should be redirected to home

### Check the API

Visit http://localhost:8000/docs to see:
- ✅ Interactive API documentation
- ✅ All available endpoints
- ✅ Request/response schemas
- ✅ Try out endpoints

### Run Tests

```bash
cd backend
source venv/bin/activate
pytest
```

You should see all tests passing ✅

## 📁 Project Structure

### Where to Find Things

**Authentication Code:**
- Backend: `backend/routes/auth.py`
- Frontend: `frontend/src/app/page.tsx` and `app/auth/verify/page.tsx`
- API Client: `frontend/src/lib/api.ts`

**Database Models:**
- `backend/models.py`

**Email Sending:**
- `backend/utils/email.py`

**UI Components:**
- `frontend/src/components/`

**Styles:**
- `frontend/src/app/globals.css`

## 🛠 Common Development Tasks

### Making Changes

1. **Edit Code**
   - Both backend and frontend auto-reload on changes
   - Save your file and refresh the browser

2. **Add a New Backend Route**
   ```python
   # backend/routes/posts.py (example for Step 2)
   from fastapi import APIRouter

   router = APIRouter(prefix="/posts", tags=["Posts"])

   @router.get("/")
   async def get_posts():
       return {"posts": []}
   ```

3. **Add a New Frontend Page**
   ```typescript
   // frontend/src/app/profile/page.tsx
   export default function ProfilePage() {
     return <div>Profile</div>;
   }
   ```

### Database Changes

1. **Modify Models**
   - Edit `backend/models.py`

2. **Create Migration**
   ```bash
   cd backend
   source venv/bin/activate
   aerich migrate --name "add_something"
   ```

3. **Apply Migration**
   ```bash
   aerich upgrade
   ```

### View Database

```bash
# Connect to database
psql plog

# List tables
\dt

# View users
SELECT * FROM users;

# Exit
\q
```

## 📚 Learn the Codebase

### Start Here (30-minute tour)

1. **Read the README** (5 min)
   - Understand the project vision
   - Review tech stack

2. **Explore Backend** (10 min)
   - Open `backend/main.py` - See how FastAPI is set up
   - Open `backend/models.py` - See the database models
   - Open `backend/routes/auth.py` - See the auth endpoints
   - Open `backend/utils/auth.py` - See auth helpers

3. **Explore Frontend** (10 min)
   - Open `frontend/src/app/page.tsx` - See the home page
   - Open `frontend/src/lib/api.ts` - See how API calls work
   - Open `frontend/src/components/Header.tsx` - See a component
   - Open `frontend/src/app/globals.css` - See the styles

4. **Test the Flow** (5 min)
   - Create a test account
   - Watch network requests in browser DevTools
   - See what API calls are made

### Key Concepts

**Magic Link Authentication:**
- User enters email
- Backend generates token and sends email
- User clicks link with token
- Backend verifies token
- New users: show signup form
- Existing users: create session and login

**Session Management:**
- After login, user gets a session token
- Token stored in localStorage
- Sent with every API request as Bearer token
- Backend validates token on protected routes

**Database Models:**
- `User` - Registered users
- `MagicLink` - One-time login tokens
- `Session` - User sessions

## 🐛 Troubleshooting

### Backend Won't Start

**Error: "Could not connect to database"**
```bash
# Check if PostgreSQL is running
brew services list  # macOS
sudo systemctl status postgresql  # Linux

# Try starting it
brew services start postgresql@14  # macOS
sudo systemctl start postgresql  # Linux
```

**Error: "Port 8000 already in use"**
```bash
# Find what's using the port
lsof -i :8000

# Kill it
kill -9 <PID>
```

### Frontend Won't Start

**Error: "Port 3000 already in use"**
```bash
# Find what's using the port
lsof -i :3000

# Kill it
kill -9 <PID>
```

**Error: "Module not found"**
```bash
# Clear and reinstall
rm -rf node_modules .next
npm install
```

### Email Not Sending

**Check SMTP credentials:**
- Verify `SMTP_USER` and `SMTP_PASSWORD` in `backend/.env`
- For Gmail, use app password (not regular password)

**View email in logs:**
- Magic link URL is printed to console
- Copy and paste it manually

### Database Issues

**Reset database:**
```bash
dropdb plog
createdb plog
cd backend
aerich init-db
```

### Import Errors (Python)

```bash
# Make sure virtual environment is active
cd backend
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

## 📖 Next Steps

### Learn More

Read these in order:
1. [ARCHITECTURE.md](../ARCHITECTURE.md) - Technical architecture
2. [CONTRIBUTING.md](../CONTRIBUTING.md) - How to contribute
3. [QUICKREF.md](../QUICKREF.md) - Quick reference commands

### Start Contributing

1. **Pick a Task**
   - Check [STATUS.md](../STATUS.md) for what's next
   - Look for "good first issue" labels on GitHub

2. **Create a Branch**
   ```bash
   git checkout -b feature/my-feature
   ```

3. **Make Changes**
   - Write code
   - Add tests
   - Update docs if needed

4. **Test**
   ```bash
   cd backend && pytest
   ```

5. **Commit**
   ```bash
   git add .
   git commit -m "Add my feature"
   ```

6. **Push & PR**
   ```bash
   git push origin feature/my-feature
   ```
   Then create a Pull Request on GitHub

### Understand the Roadmap

We're following a 5-step development plan:

1. ✅ **Step 1: Project Scaffold & Basic Auth** (Complete!)
2. 🔄 **Step 2: Posts & Feed** (Next up)
3. ⏳ **Step 3: Friend System**
4. ⏳ **Step 4: User Search & Profile**
5. ⏳ **Step 5: Polishing & Deployment**

Check [STATUS.md](../STATUS.md) for details.

## 💬 Get Help

- **Questions?** Check [QUICKREF.md](../QUICKREF.md)
- **Stuck?** Review documentation
- **Bug?** Open a GitHub issue
- **Idea?** Open a GitHub discussion

## 🎉 You're Ready!

You now have:
- ✅ A working development environment
- ✅ Understanding of project structure
- ✅ Knowledge of common tasks
- ✅ Resources for learning more

Happy coding! Welcome to the Plog team! 📷

---

**Need more help?** Check the other docs:
- [README.md](../README.md) - Project overview
- [SETUP.md](../SETUP.md) - Detailed setup
- [ARCHITECTURE.md](../ARCHITECTURE.md) - Technical details
- [CONTRIBUTING.md](../CONTRIBUTING.md) - Contribution guide
