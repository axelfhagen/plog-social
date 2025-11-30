# Plog

A minimalist, private social media platform for sharing photos with close friends.

## Features

- Magic link authentication (passwordless)
- Photo sharing with captions
- Chronological feed
- Clean, minimalist design
- All UI text in Norwegian (Bokmål)

## Tech Stack

### Backend
- **FastAPI** - Modern Python web framework
- **Tortoise ORM** - Async ORM for database operations
- **SQLite** - Database (PostgreSQL for production)
- **Pillow** - Image processing and thumbnails
- **aiosmtplib** - Email sending for magic links

### Frontend
- **Next.js 15** - React framework with App Router
- **TypeScript** - Type-safe JavaScript
- **Tailwind CSS** - Utility-first CSS framework

## Project Structure

```
plog-website/
├── backend/
│   ├── main.py              # FastAPI application entry point
│   ├── config.py            # Configuration and settings
│   ├── models.py            # Database models
│   ├── routes/              # API route handlers
│   │   ├── auth.py         # Authentication endpoints
│   │   └── posts.py        # Post management endpoints
│   ├── utils/              # Utility modules
│   │   ├── auth.py        # Auth helpers (tokens, sessions)
│   │   ├── email.py       # Email sending
│   │   └── image.py       # Image processing
│   └── .env               # Environment variables
├── frontend/
│   ├── src/
│   │   ├── app/           # Next.js app directory
│   │   ├── components/    # React components
│   │   └── lib/          # Utilities and API client
│   └── public/           # Static assets
└── README.md
```

## Setup

### Backend

1. Navigate to backend directory:
```bash
cd backend
```

2. Create and activate virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install fastapi uvicorn tortoise-orm aerich pillow aiosmtplib python-dotenv pydantic-settings email-validator
```

4. Set up environment variables (`.env` file):
```env
DATABASE_URL=sqlite://db.sqlite3
SECRET_KEY=your-secret-key-change-in-production
ENVIRONMENT=development
FRONTEND_URL=http://localhost:3000

SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@example.com
SMTP_PASSWORD=your-password
SMTP_FROM=noreply@plog.app

MAGIC_LINK_EXPIRY_MINUTES=15
```

5. Run the server:
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The backend will be available at `http://localhost:8000`

### Frontend

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Create `.env.local`:
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

4. Run the development server:
```bash
npm run dev
```

The frontend will be available at `http://localhost:3000`

## Development

### Authentication Flow

1. User enters their email
2. Backend generates a magic link token and sends it via email
3. User clicks the magic link
4. If new user: they choose a username
5. If existing user: they're logged in directly
6. Backend creates a session token (30-day expiry)
7. Frontend stores the token and uses it for authenticated requests

### Image Upload

1. User selects an image file (max 10MB)
2. Frontend sends multipart/form-data to backend
3. Backend validates the image
4. Backend creates a thumbnail (max 800px width)
5. Backend saves both original and thumbnail
6. Backend stores paths in database
7. Images are served as static files

## API Endpoints

### Authentication
- `POST /auth/request-magic-link` - Request magic link via email
- `POST /auth/verify` - Verify magic link and login (existing users)
- `POST /auth/signup` - Complete signup with username (new users)
- `GET /auth/me` - Get current user info
- `POST /auth/logout` - Logout current session

### Posts
- `POST /posts/` - Create new post (with image upload)
- `GET /posts/feed` - Get chronological feed
- `GET /posts/{id}` - Get specific post
- `PATCH /posts/{id}/caption` - Update post caption
- `DELETE /posts/{id}` - Delete post

## Database Models

- **User** - User accounts (email, username, full_name, bio)
- **MagicLink** - One-time magic link tokens for authentication
- **Session** - User sessions with bearer tokens
- **Post** - User posts with images and captions

## Features Roadmap

### Implemented ✅
- [x] Magic link authentication
- [x] User signup with username
- [x] Image upload with thumbnail generation
- [x] Chronological feed
- [x] Post captions
- [x] Edit/delete own posts

### Planned 🚧
- [ ] Friend system (mutual follows)
- [ ] Friend requests
- [ ] Feed filtered by friends only
- [ ] User profiles
- [ ] User search
- [ ] Image compression optimization
- [ ] Mobile responsive design improvements

## License

MIT License - see LICENSE file for details

## Development Notes

- In development mode, email sending failures are caught and magic links are printed to the console
- The backend uses SQLite by default - use PostgreSQL for production
- All timestamps use timezone-aware datetimes (UTC)
- Magic links are single-use and expire after 15 minutes
- Session tokens last 30 days
