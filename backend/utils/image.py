import os
import uuid
from PIL import Image
from fastapi import UploadFile, HTTPException

UPLOAD_DIR = "uploads"
THUMBNAIL_DIR = "thumbnails"
ALLOWED_EXTENSIONS = {"jpg", "jpeg", "png", "gif", "webp"}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB
THUMBNAIL_MAX_WIDTH = 800


def ensure_directories():
    """Ensure upload directories exist"""
    os.makedirs(UPLOAD_DIR, exist_ok=True)
    os.makedirs(THUMBNAIL_DIR, exist_ok=True)


def validate_image(file: UploadFile) -> str:
    """Validate image file and return extension"""
    if not file.filename:
        raise HTTPException(status_code=400, detail="No filename provided")

    extension = file.filename.lower().split(".")[-1]
    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid file type. Allowed: {', '.join(ALLOWED_EXTENSIONS)}"
        )

    return extension


def generate_filename(extension: str) -> str:
    """Generate a unique filename"""
    return f"{uuid.uuid4()}.{extension}"


async def save_image(file: UploadFile) -> tuple[str, str]:
    """
    Save uploaded image and create thumbnail
    Returns: (image_path, thumbnail_path)
    """
    ensure_directories()
    extension = validate_image(file)

    # Read file content
    content = await file.read()

    # Check file size
    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(status_code=400, detail="File too large (max 10MB)")

    # Generate filename
    filename = generate_filename(extension)
    image_path = os.path.join(UPLOAD_DIR, filename)
    thumbnail_path = os.path.join(THUMBNAIL_DIR, filename)

    # Save original image
    with open(image_path, "wb") as f:
        f.write(content)

    # Create and save thumbnail
    try:
        img = Image.open(image_path)

        # Convert RGBA to RGB if necessary
        if img.mode in ("RGBA", "LA", "P"):
            background = Image.new("RGB", img.size, (255, 255, 255))
            if img.mode == "P":
                img = img.convert("RGBA")
            background.paste(img, mask=img.split()[-1] if img.mode in ("RGBA", "LA") else None)
            img = background

        # Resize if wider than max width
        if img.width > THUMBNAIL_MAX_WIDTH:
            ratio = THUMBNAIL_MAX_WIDTH / img.width
            new_height = int(img.height * ratio)
            img = img.resize((THUMBNAIL_MAX_WIDTH, new_height), Image.Resampling.LANCZOS)

        # Save thumbnail
        img.save(thumbnail_path, format="JPEG", quality=85, optimize=True)

    except Exception as e:
        # Clean up if thumbnail creation fails
        if os.path.exists(image_path):
            os.remove(image_path)
        raise HTTPException(status_code=500, detail=f"Failed to process image: {str(e)}")

    # Return paths relative to static file mount points
    return image_path, thumbnail_path


def delete_image(image_path: str, thumbnail_path: str):
    """Delete image and thumbnail files"""
    try:
        if os.path.exists(image_path):
            os.remove(image_path)
        if os.path.exists(thumbnail_path):
            os.remove(thumbnail_path)
    except Exception as e:
        print(f"Error deleting image files: {e}")
