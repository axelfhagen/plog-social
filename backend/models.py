from tortoise import fields, models
from datetime import datetime, timezone


class User(models.Model):
    id = fields.IntField(pk=True)
    email = fields.CharField(max_length=255, unique=True, index=True)
    username = fields.CharField(max_length=50, unique=True, index=True)
    full_name = fields.CharField(max_length=100, null=True)
    bio = fields.TextField(null=True)
    created_at = fields.DatetimeField(auto_now_add=True)
    is_active = fields.BooleanField(default=True)

    class Meta:
        table = "users"

    def __str__(self):
        return self.username


class MagicLink(models.Model):
    id = fields.IntField(pk=True)
    email = fields.CharField(max_length=255, index=True)
    token = fields.CharField(max_length=255, unique=True, index=True)
    created_at = fields.DatetimeField(auto_now_add=True)
    expires_at = fields.DatetimeField()
    used = fields.BooleanField(default=False)

    class Meta:
        table = "magic_links"

    def is_expired(self):
        return datetime.now(timezone.utc) > self.expires_at

    def __str__(self):
        return f"MagicLink for {self.email}"


class Session(models.Model):
    id = fields.IntField(pk=True)
    user = fields.ForeignKeyField("models.User", related_name="sessions", on_delete=fields.CASCADE)
    token = fields.CharField(max_length=255, unique=True, index=True)
    created_at = fields.DatetimeField(auto_now_add=True)
    expires_at = fields.DatetimeField()
    is_active = fields.BooleanField(default=True)

    class Meta:
        table = "sessions"

    def is_expired(self):
        return datetime.now(timezone.utc) > self.expires_at

    def __str__(self):
        return f"Session for user {self.user_id}"


class Post(models.Model):
    id = fields.IntField(pk=True)
    user = fields.ForeignKeyField("models.User", related_name="posts", on_delete=fields.CASCADE)
    image_path = fields.CharField(max_length=500)
    thumbnail_path = fields.CharField(max_length=500)
    caption = fields.TextField(null=True)
    created_at = fields.DatetimeField(auto_now_add=True, index=True)

    class Meta:
        table = "posts"
        ordering = ["-created_at"]

    def __str__(self):
        return f"Post by {self.user_id} at {self.created_at}"
