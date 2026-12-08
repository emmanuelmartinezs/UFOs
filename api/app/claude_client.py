"""Thin wrapper around the Anthropic SDK used by the API routes."""

from functools import lru_cache

import anthropic

from . import config


class ClaudeRefusal(Exception):
    """Raised when Claude (and its fallback) declines the request."""


@lru_cache(maxsize=1)
def get_client() -> anthropic.Anthropic:
    # Reads ANTHROPIC_API_KEY (or an `ant auth login` profile) from the environment.
    return anthropic.Anthropic()


def ask_claude(messages: list[dict]) -> str:
    """Send a conversation to Claude and return the reply text.

    `messages` is a list of {"role": "user" | "assistant", "content": str},
    ending with a user turn.
    """
    response = get_client().beta.messages.create(
        model=config.CLAUDE_MODEL,
        max_tokens=config.MAX_TOKENS,
        system=config.SYSTEM_PROMPT,
        messages=messages,
        output_config={"effort": config.CLAUDE_EFFORT},
        # If the main model declines for safety reasons, the API retries on a
        # suitable fallback model inside the same call.
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
    )
    if response.stop_reason == "refusal":
        raise ClaudeRefusal("The request was declined.")
    return "".join(block.text for block in response.content if block.type == "text")
