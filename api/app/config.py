"""Settings read from the environment (see .env.example at the repo root)."""

import os

from dotenv import load_dotenv

load_dotenv()

CLAUDE_MODEL = os.getenv("CLAUDE_MODEL", "claude-opus-5-5")
CLAUDE_EFFORT = os.getenv("CLAUDE_EFFORT", "medium")
MAX_TOKENS = int(os.getenv("CLAUDE_MAX_TOKENS", "16000"))

SYSTEM_PROMPT = os.getenv(
    "EMMETT_SYSTEM_PROMPT",
    "You are the EMMETT AI assistant. EMMETT is a Georgia-based precision "
    "tech-site engineering firm: commercial site preparation, subgrade "
    "excavation, structural foundations, heavy equipment mobilization and "
    "site surveying coordination. Answer clearly and professionally. If a "
    "question needs a site visit, a quote or a licensed engineer, say so and "
    "offer to connect the customer with the EMMETT team.",
)
