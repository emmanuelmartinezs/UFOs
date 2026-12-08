# EMMETT AI service (Python)

FastAPI service that powers EMMETT's AI features with Claude, and serves the HTML5 front end in `../web`.

## Run locally
```bash
cd api
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
cp ../.env.example ../.env   # then add your ANTHROPIC_API_KEY
uvicorn app.main:app --reload
```
Open http://localhost:8000 for the chat page, or http://localhost:8000/docs for the API.

## Endpoints
- `GET /api/health`: service status and model in use.
- `POST /api/chat`: body `{"messages": [{"role": "user", "content": "..."}]}`, returns `{"reply": "..."}`.

## Test and lint
```bash
pytest
ruff check .
```

## Settings
See `../.env.example`. The default model is Claude Opus 5.5 (`claude-opus-5-5`); change `CLAUDE_MODEL` to use another.
