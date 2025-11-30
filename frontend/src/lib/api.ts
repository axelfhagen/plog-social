const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export interface Post {
  id: number;
  user_id: number;
  username: string;
  full_name?: string;
  image_url: string;
  thumbnail_url: string;
  caption?: string;
  created_at: string;
}

export interface User {
  id: number;
  email: string;
  username: string;
  full_name?: string;
  bio?: string;
  created_at: string;
}

class ApiClient {
  private baseUrl: string;
  private token: string | null = null;

  constructor(baseUrl: string) {
    this.baseUrl = baseUrl;

    if (typeof window !== "undefined") {
      this.token = localStorage.getItem("token");
    }
  }

  private async request(endpoint: string, options: RequestInit = {}) {
    const headers: HeadersInit = {
      ...options.headers,
    };

    if (this.token && !options.body?.toString().includes("FormData")) {
      headers["Authorization"] = `Bearer ${this.token}`;
    }

    if (!(options.body instanceof FormData)) {
      headers["Content-Type"] = "application/json";
    }

    if (this.token && options.body instanceof FormData) {
      headers["Authorization"] = `Bearer ${this.token}`;
    }

    const response = await fetch(`${this.baseUrl}${endpoint}`, {
      ...options,
      headers,
    });

    if (!response.ok) {
      const error = await response.json().catch(() => ({ detail: "Unknown error" }));
      throw new Error(error.detail || `HTTP ${response.status}`);
    }

    return response.json();
  }

  async requestMagicLink(email: string) {
    return this.request("/auth/request-magic-link", {
      method: "POST",
      body: JSON.stringify({ email }),
    });
  }

  async verifyMagicLink(token: string) {
    const data = await this.request("/auth/verify", {
      method: "POST",
      body: JSON.stringify({ token }),
    });

    this.setToken(data.token);
    return data;
  }

  async signup(token: string, username: string, fullName?: string) {
    const data = await this.request("/auth/signup", {
      method: "POST",
      body: JSON.stringify({ token, username, full_name: fullName }),
    });

    this.setToken(data.token);
    return data;
  }

  async getCurrentUser(): Promise<User> {
    return this.request("/auth/me");
  }

  async uploadPost(image: File, caption?: string): Promise<Post> {
    const formData = new FormData();
    formData.append("image", image);
    if (caption) {
      formData.append("caption", caption);
    }

    return this.request("/posts/", {
      method: "POST",
      body: formData,
    });
  }

  async getFeed(limit: number = 10, offset: number = 0): Promise<Post[]> {
    return this.request(`/posts/feed?limit=${limit}&offset=${offset}`);
  }

  async updateCaption(postId: number, caption: string) {
    return this.request(`/posts/${postId}/caption`, {
      method: "PATCH",
      body: JSON.stringify({ caption }),
    });
  }

  async deletePost(postId: number) {
    return this.request(`/posts/${postId}`, {
      method: "DELETE",
    });
  }

  setToken(token: string) {
    this.token = token;
    if (typeof window !== "undefined") {
      localStorage.setItem("token", token);
    }
  }

  logout() {
    this.token = null;
    if (typeof window !== "undefined") {
      localStorage.removeItem("token");
    }
  }
}

export const api = new ApiClient(API_BASE_URL);
