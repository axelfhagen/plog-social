"use client";

import { useState } from "react";
import { api, Post } from "@/lib/api";

interface PostCardProps {
  post: Post;
  currentUserId: number | null;
  onDelete: (postId: number) => void;
}

export default function PostCard({ post, currentUserId, onDelete }: PostCardProps) {
  const [isEditing, setIsEditing] = useState(false);
  const [caption, setCaption] = useState(post.caption || "");
  const [saving, setSaving] = useState(false);
  const [showFullImage, setShowFullImage] = useState(false);

  const isOwner = currentUserId === post.user_id;

  const handleSaveCaption = async () => {
    setSaving(true);
    try {
      await api.updateCaption(post.id, caption);
      post.caption = caption;
      setIsEditing(false);
    } catch (err) {
      console.error("Failed to update caption:", err);
    } finally {
      setSaving(false);
    }
  };

  const handleDelete = async () => {
    if (!confirm("Er du sikker på at du vil slette dette innlegget?")) return;

    try {
      await api.deletePost(post.id);
      onDelete(post.id);
    } catch (err) {
      console.error("Failed to delete post:", err);
    }
  };

  const formatDate = (dateString: string) => {
    const date = new Date(dateString);
    return date.toLocaleDateString("no-NO", {
      day: "numeric",
      month: "long",
      year: "numeric",
      hour: "2-digit",
      minute: "2-digit",
    });
  };

  return (
    <>
      <div className="card">
        <div className="flex items-center justify-between mb-4">
          <div>
            <h3 className="font-bold">{post.full_name || post.username}</h3>
            <p className="text-sm text-gray-500">@{post.username}</p>
          </div>
          {isOwner && (
            <div className="flex gap-2">
              <button
                onClick={() => setIsEditing(!isEditing)}
                className="btn btn-sm btn-secondary"
              >
                {isEditing ? "Avbryt" : "Rediger"}
              </button>
              <button onClick={handleDelete} className="btn btn-sm btn-secondary text-red-600">
                Slett
              </button>
            </div>
          )}
        </div>

        <div className="post-image-container mb-4 cursor-pointer" onClick={() => setShowFullImage(true)}>
          <img
            src={`http://localhost:8000${post.thumbnail_url}`}
            alt={post.caption || "Post image"}
          />
        </div>

        {isEditing ? (
          <div>
            <textarea
              value={caption}
              onChange={(e) => setCaption(e.target.value)}
              className="input mb-2"
              rows={3}
              disabled={saving}
              maxLength={500}
            />
            <button
              onClick={handleSaveCaption}
              className="btn btn-primary btn-sm"
              disabled={saving}
            >
              {saving ? "Lagrer..." : "Lagre"}
            </button>
          </div>
        ) : (
          post.caption && <p className="mb-2 whitespace-pre-wrap">{post.caption}</p>
        )}

        <p className="text-sm text-gray-500">{formatDate(post.created_at)}</p>
      </div>

      {showFullImage && (
        <div
          className="fixed inset-0 bg-black bg-opacity-90 flex items-center justify-center z-50 p-4"
          onClick={() => setShowFullImage(false)}
        >
          <div className="max-w-4xl max-h-full">
            <img
              src={`http://localhost:8000${post.image_url}`}
              alt={post.caption || "Post image"}
              className="max-w-full max-h-full object-contain"
            />
          </div>
        </div>
      )}
    </>
  );
}
