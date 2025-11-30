# 🚀 Start Here - Plog Project

Welcome! This is your entry point to the Plog project.

## What is Plog?

Plog is a minimalist, private social media platform for sharing photos with mutual friends. No ads, no likes, no comments, no algorithms - just photos and friends.

Think Instagram without the anxiety, or a private photo-sharing app that actually respects your time and privacy.

## Current Status

✅ **Step 1 Complete: Project Scaffold & Basic Auth**

You have a fully functional authentication system with:
- Magic link email login (no passwords!)
- User registration with username
- Session management
- Clean Norwegian UI
- Comprehensive documentation

## Quick Links

### 🎯 I Want To...

**...get started developing**
→ Read [docs/GETTING_STARTED.md](docs/GETTING_STARTED.md)

**...understand the project vision**
→ Read [docs/PROJECT_OVERVIEW.md](docs/PROJECT_OVERVIEW.md)

**...set up my environment**
→ Read [SETUP.md](SETUP.md)

**...understand the architecture**
→ Read [ARCHITECTURE.md](ARCHITECTURE.md)

**...contribute code**
→ Read [CONTRIBUTING.md](CONTRIBUTING.md)

**...find quick commands**
→ Read [QUICKREF.md](QUICKREF.md)

**...see what's done and what's next**
→ Read [STATUS.md](STATUS.md)

**...understand the technical details**
→ Read [docs/STEP1_COMPLETE.md](docs/STEP1_COMPLETE.md)

## 5-Minute Start

If you just want to see it running:

```bash
# 1. Clone and enter directory
cd plog-website

# 2. Run setup (installs everything)
./scripts/setup.sh

# 3. Configure email in backend/.env
nano backend/.env  # Add your SMTP credentials

# 4. Start development
./scripts/dev.sh

# 5. Open browser
# http://localhost:3000
```

That's it! You should see the Plog login page.

## Project Structure at a Glance

```
plog-website/
├── backend/          # FastAPI + PostgreSQL
├── frontend/         # Next.js + TypeScript
├── docs/             # Detailed documentation
├── scripts/          # Setup and dev tools
└── [docs files]      # Project documentation
```

## What You Can Do Right Now

### If You're a Developer

1. **Set up environment** (10 min)
   ```bash
   ./scripts/setup.sh
   ```

2. **Test the auth flow** (5 min)
   - Run the app
   - Create an account
   - Login and logout

3. **Explore the code** (20 min)
   - Backend: `backend/main.py`, `routes/auth.py`
   - Frontend: `frontend/src/app/page.tsx`, `lib/api.ts`
   - Models: `backend/models.py`

4. **Read the docs** (30 min)
   - Start with [docs/GETTING_STARTED.md](docs/GETTING_STARTED.md)
   - Then [ARCHITECTURE.md](ARCHITECTURE.md)
   - Finally [CONTRIBUTING.md](CONTRIBUTING.md)

### If You're a Designer

1. **See the current UI** (5 min)
   - Set up and run the app
   - Navigate through the flows
   - Note the minimalist aesthetic

2. **Review design principles** (10 min)
   - Read [docs/PROJECT_OVERVIEW.md](docs/PROJECT_OVERVIEW.md)
   - Note the "calm, minimal, Norwegian" approach
   - See the current Tailwind setup

3. **Identify improvements** (ongoing)
   - Mobile responsiveness
   - Visual hierarchy
   - Accessibility
   - User experience flows

### If You're a Project Manager

1. **Understand the vision** (15 min)
   - Read [docs/PROJECT_OVERVIEW.md](docs/PROJECT_OVERVIEW.md)
   - Review the 5-step development plan

2. **Check progress** (5 min)
   - Read [STATUS.md](STATUS.md)
   - See what's done and what's next

3. **Review documentation** (10 min)
   - Note the comprehensive docs
   - Check the contribution guidelines
   - Review the roadmap

### If You're Just Curious

1. **Read the overview** (10 min)
   - [docs/PROJECT_OVERVIEW.md](docs/PROJECT_OVERVIEW.md)

2. **See what's built** (5 min)
   - [docs/STEP1_COMPLETE.md](docs/STEP1_COMPLETE.md)

3. **Check the tech stack** (5 min)
   - [ARCHITECTURE.md](ARCHITECTURE.md)

## File Guide

### Essential Reading (everyone)
- `START_HERE.md` (this file) - Entry point
- `README.md` - Project overview and quick start
- `docs/PROJECT_OVERVIEW.md` - Vision and philosophy
- `STATUS.md` - What's done and what's next

### For Developers
- `docs/GETTING_STARTED.md` - Complete beginner guide
- `SETUP.md` - Detailed setup instructions
- `ARCHITECTURE.md` - Technical architecture
- `CONTRIBUTING.md` - How to contribute
- `QUICKREF.md` - Command reference
- `docs/STEP1_COMPLETE.md` - Step 1 summary

### Reference Material
- `CHANGELOG.md` - Version history
- `LICENSE` - MIT License
- `.github/pull_request_template.md` - PR template

### Backend Specific
- `backend/README.md` - Backend documentation
- `backend/.env.example` - Environment template
- `backend/requirements.txt` - Python dependencies

### Frontend Specific
- `frontend/README.md` - Frontend documentation
- `frontend/.env.local.example` - Environment template
- `frontend/package.json` - Node dependencies

## Development Plan

### ✅ Step 1: Project Scaffold & Basic Auth (COMPLETE)
- FastAPI backend with PostgreSQL
- Next.js frontend with TypeScript
- Magic link authentication
- Session management
- Clean Norwegian UI

### 🔄 Step 2: Posts & Feed (NEXT - 1-2 weeks)
- Photo upload with captions
- Image resizing and thumbnails
- Chronological feed view
- Edit captions
- Pagination

### ⏳ Step 3: Friend System (1 week)
- Friend requests
- Mutual friendship requirement
- Accept/reject requests
- Feed filtering

### ⏳ Step 4: User Search & Profile (1 week)
- User search by username
- User profiles
- Profile editing
- View friend's posts

### ⏳ Step 5: Polishing & Deployment (1 week)
- Mobile optimization
- Performance improvements
- Security hardening
- Production deployment

## Tech Stack

**Backend:**
- FastAPI (Python web framework)
- PostgreSQL (Database)
- Tortoise ORM (Database ORM)
- Aerich (Migrations)

**Frontend:**
- Next.js 15 (React framework)
- TypeScript (Type safety)
- Tailwind CSS (Styling)

**Infrastructure:**
- Docker (Containerization)
- Pytest (Testing)

## Key Features

✅ **Implemented:**
- Magic link email authentication
- User registration
- Session management
- Protected routes
- API documentation

⏳ **Coming Next:**
- Photo upload and storage
- Chronological feed
- Friend requests
- User search
- Profile pages

## Important Notes

### Email Configuration Required
The authentication system requires SMTP configuration. See `backend/.env.example` and [SETUP.md](SETUP.md) for details.

### Not Production Ready
Step 1 is development-ready but NOT production-ready. Production deployment will be covered in Step 5.

### All UI in Norwegian
The user interface is in Norwegian (Bokmål). All code, comments, and documentation are in English.

## Next Steps

### Today
1. Run `./scripts/setup.sh`
2. Configure email in `backend/.env`
3. Run `./scripts/dev.sh`
4. Test the authentication flow

### This Week
1. Read [docs/GETTING_STARTED.md](docs/GETTING_STARTED.md)
2. Explore the codebase
3. Run the tests
4. Review [STATUS.md](STATUS.md) for next tasks

### This Month
1. Contribute to Step 2 (Posts & Feed)
2. Add tests
3. Improve documentation
4. Share feedback

## Getting Help

**Questions about setup?**
→ [SETUP.md](SETUP.md) or [docs/GETTING_STARTED.md](docs/GETTING_STARTED.md)

**Questions about the code?**
→ [ARCHITECTURE.md](ARCHITECTURE.md) or [QUICKREF.md](QUICKREF.md)

**Want to contribute?**
→ [CONTRIBUTING.md](CONTRIBUTING.md)

**Found a bug?**
→ Open a GitHub issue

**Have an idea?**
→ Open a GitHub discussion

## Contact & Community

- **Issues**: Use GitHub Issues for bugs
- **Discussions**: Use GitHub Discussions for ideas
- **Pull Requests**: Follow [CONTRIBUTING.md](CONTRIBUTING.md)

## License

MIT License - See [LICENSE](LICENSE) file

---

## Ready to Start?

Choose your path:

**🚀 I want to start coding RIGHT NOW**
```bash
./scripts/setup.sh && ./scripts/dev.sh
```

**📚 I want to understand everything first**
→ Read [docs/GETTING_STARTED.md](docs/GETTING_STARTED.md)

**🎨 I want to see what it looks like**
→ Set up and go to http://localhost:3000

**🤔 I want to understand the vision**
→ Read [docs/PROJECT_OVERVIEW.md](docs/PROJECT_OVERVIEW.md)

---

**Welcome to Plog! Let's build a calmer internet together.** 📷 ✨
