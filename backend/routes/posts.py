from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from pydantic import BaseModel
from typing import Optional
from models import User, Post
from utils.auth import get_current_user
from utils.image import save_image, delete_image

router = APIRouter(prefix="/posts", tags=["Posts"])


class PostResponse(BaseModel):
    id: int
    user_id: int
    username: str
    full_name: Optional[str]
    image_url: str
    thumbnail_url: str
    caption: Optional[str]
    created_at: str


@router.post("/", response_model=PostResponse)
async def create_post(
    image: UploadFile = File(...),
    caption: Optional[str] = Form(None),
    current_user: User = Depends(get_current_user)
):
    """Create a new post with an image"""
    # Save image and create thumbnail
    image_path, thumbnail_path = await save_image(image)

    # Create post in database
    post = await Post.create(
        user=current_user,
        image_path=image_path,
        thumbnail_path=thumbnail_path,
        caption=caption
    )

    return {
        "id": post.id,
        "user_id": current_user.id,
        "username": current_user.username,
        "full_name": current_user.full_name,
        "image_url": f"/{image_path}",
        "thumbnail_url": f"/{thumbnail_path}",
        "caption": post.caption,
        "created_at": post.created_at.isoformat()
    }


@router.get("/feed", response_model=list[PostResponse])
async def get_feed(
    limit: int = 10,
    offset: int = 0,
    current_user: User = Depends(get_current_user)
):
    """Get feed of posts"""
    # For now, show all posts. Later we'll filter by friends.
    posts = await Post.filter().prefetch_related("user").offset(offset).limit(limit)

    return [
        {
            "id": post.id,
            "user_id": post.user.id,
            "username": post.user.username,
            "full_name": post.user.full_name,
            "image_url": f"/{post.image_path}",
            "thumbnail_url": f"/{post.thumbnail_path}",
            "caption": post.caption,
            "created_at": post.created_at.isoformat()
        }
        for post in posts
    ]


@router.get("/{post_id}", response_model=PostResponse)
async def get_post(post_id: int, current_user: User = Depends(get_current_user)):
    """Get a specific post"""
    post = await Post.get_or_none(id=post_id).prefetch_related("user")

    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    return {
        "id": post.id,
        "user_id": post.user.id,
        "username": post.user.username,
        "full_name": post.user.full_name,
        "image_url": f"/{post.image_path}",
        "thumbnail_url": f"/{post.thumbnail_path}",
        "caption": post.caption,
        "created_at": post.created_at.isoformat()
    }


class CaptionUpdate(BaseModel):
    caption: str


@router.patch("/{post_id}/caption")
async def update_caption(
    post_id: int,
    data: CaptionUpdate,
    current_user: User = Depends(get_current_user)
):
    """Update post caption"""
    post = await Post.get_or_none(id=post_id).prefetch_related("user")

    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    if post.user.id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to edit this post")

    post.caption = data.caption
    await post.save()

    return {"message": "Caption updated successfully"}


@router.delete("/{post_id}")
async def delete_post(post_id: int, current_user: User = Depends(get_current_user)):
    """Delete a post"""
    post = await Post.get_or_none(id=post_id).prefetch_related("user")

    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    if post.user.id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to delete this post")

    # Delete image files
    delete_image(post.image_path, post.thumbnail_path)

    # Delete post from database
    await post.delete()

    return {"message": "Post deleted successfully"}
