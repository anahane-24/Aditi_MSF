"""Check that the configured Purdue GenAI Studio key can see MODEL."""

from __future__ import annotations

import sys
from pathlib import Path

from openai import OpenAI

import desk_steps
from desk_app import GENAI_BASE_URL


BASE = Path(__file__).resolve().parent


def main() -> int:
    env = desk_steps.read_env(BASE / ".env")
    api_key = env.get("API_KEY", "").strip()
    model = env.get("MODEL", "").strip()
    if not api_key or not model:
        print("Set API_KEY and MODEL in the local .env file.", file=sys.stderr)
        return 2

    print(f"Configured model: {model}")
    try:
        client = OpenAI(
            api_key=api_key,
            base_url=GENAI_BASE_URL,
            timeout=30,
            max_retries=0,
        )
        available = {item.id for item in client.models.list().data}
    except Exception as exc:
        message = str(exc).replace(api_key, "<redacted>")
        print(
            f"Could not check model access ({type(exc).__name__}): {message}",
            file=sys.stderr,
        )
        return 1

    if model not in available:
        print("This API key cannot see the configured model.", file=sys.stderr)
        print(
            "Check the model ID and API key in Purdue GenAI Studio. "
            "Do not print or share the key.",
            file=sys.stderr,
        )
        return 1

    print("The API key can see the configured model.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
