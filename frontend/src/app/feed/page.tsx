"use client";

import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { api, Post } from "@/lib/api";
import Header from "@/components/Header";
import UploadForm from "@/components/UploadForm";
import PostCard from "@/components/PostCard";

export default function FeedPage() {
  const [posts, setPosts] = useState<Post[]>([]);
  const [loading, setLoading] = useState(true);
  const [hasMore, setHasMore] = useState(true);
  const [currentUserId, setCurrentUserId] = useState<number | null>(null);
  const router = useRouter();

  useEffect(() => {
    const checkAuth = async () => {
      try {
        const user = await api.getCurrentUser();
        setCurrentUserId(user.id);
        await loadPosts();
      } catch (err) {
        router.push("/");
      }
    };

    checkAuth();
  }, [router]);

  const loadPosts = async (offset: number = 0) => {
    try {
      const newPosts = await api.getFeed(10, offset);

      if (offset === 0) {
        setPosts(newPosts);
      } else {
        setPosts((prev) => [...prev, ...newPosts]);
      }

      if (newPosts.length < 10) {
        setHasMore(false);
      }
    } catch (err: any) {
      console.error("Failed to load posts:", err);
    } finally {
      setLoading(false);
    }
  };

  const handleLoadMore = () => {
    loadPosts(posts.length);
  };

  const handleDelete = (postId: number) => {
    setPosts((prev) => prev.filter((p) => p.id !== postId));
  };

  const handleLogout = () => {
    api.logout();
    router.push("/");
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <div className="text-4xl mb-4">⏳</div>
          <p className="text-gray-600">Laster...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen flex flex-col">
      <Header onLogout={handleLogout} />

      <main className="flex-1 max-w-2xl mx-auto w-full px-4 py-8">
        <UploadForm onUploadSuccess={() => loadPosts(0)} />

        <div className="space-y-6 mt-8">
          {posts.length === 0 ? (
            <div className="card text-center text-gray-600">
              <p>Ingen innlegg ennå. Last opp det første!</p>
            </div>
          ) : (
            posts.map((post) => (
              <PostCard
                key={post.id}
                post={post}
                currentUserId={currentUserId}
                onDelete={handleDelete}
              />
            ))
          )}
        </div>

        {hasMore && posts.length > 0 && (
          <div className="mt-6 text-center">
            <button onClick={handleLoadMore} className="btn btn-secondary">
              Last mer
            </button>
          </div>
        )}
      </main>
    </div>
  );
}
