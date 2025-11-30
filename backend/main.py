from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from tortoise.contrib.fastapi import register_tortoise
from config import get_settings
from routes.auth import router as auth_router
from routes.posts import router as posts_router

settings = get_settings()

app = FastAPI(title="Plog API", version="1.0.0")

# CORS middleware - must be added before routes
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins in development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["*"],
)

# Mount static files for uploads
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")
app.mount("/thumbnails", StaticFiles(directory="thumbnails"), name="thumbnails")

# Register routers
app.include_router(auth_router)
app.include_router(posts_router)

# Register Tortoise ORM
register_tortoise(
    app,
    db_url=settings.database_url,
    modules={"models": ["models"]},
    generate_schemas=True,
    add_exception_handlers=True,
)


@app.get("/")
async def root():
    return {"message": "Plog API is running"}


@app.get("/health")
async def health():
    return {"status": "healthy"}
