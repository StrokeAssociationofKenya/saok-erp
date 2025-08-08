#!/usr/bin/env bash
# Production start script for FastAPI on Railway (or any PaaS)
set -e
# Install any pending Python packages if a virtualenv is used by platform - optional
# Export default host/port if not set
HOST="${HOST:-0.0.0.0}"
PORT="${PORT:-8000}"
# Wait for DATABASE_URL readiness could be added here
echo "Starting SAoK backend on ${HOST}:${PORT}"
exec uvicorn main:app --host ${HOST} --port ${PORT} --proxy-headers --limit-concurrency 100 --timeout-keep-alive 30
