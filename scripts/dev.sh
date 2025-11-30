#!/bin/bash

# Plog Development Script
# Starts both backend and frontend in a single terminal using tmux

set -e

if ! command -v tmux &> /dev/null; then
    echo "❌ tmux is not installed"
    echo "Install it with: brew install tmux (macOS) or apt install tmux (Ubuntu)"
    exit 1
fi

SESSION_NAME="plog-dev"

# Check if session exists
if tmux has-session -t $SESSION_NAME 2>/dev/null; then
    echo "Session '$SESSION_NAME' already exists. Attaching..."
    tmux attach-session -t $SESSION_NAME
    exit 0
fi

echo "🚀 Starting Plog development environment..."

# Create new session
tmux new-session -d -s $SESSION_NAME -n "plog"

# Split window vertically
tmux split-window -h -t $SESSION_NAME

# Left pane: Backend
tmux send-keys -t $SESSION_NAME:0.0 "cd backend && source venv/bin/activate && uvicorn main:app --reload" C-m

# Right pane: Frontend
tmux send-keys -t $SESSION_NAME:0.1 "cd frontend && npm run dev" C-m

# Attach to session
tmux attach-session -t $SESSION_NAME
