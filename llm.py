"""One place that decides which OpenAI-compatible provider the twin talks to.

- If EACHLABS_API_KEY is set, requests go to the each::labs LLM Router
  (https://api.eachlabs.ai/v1). Model names use the `provider/model` format.
- Otherwise the official OpenAI API is used with OPENAI_API_KEY.

MODEL_NAME overrides the default model for either provider.
"""

import hashlib
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True)

EACHLABS_BASE_URL = "https://api.eachlabs.ai/v1"

if os.getenv("EACHLABS_API_KEY"):
    PROVIDER = "eachlabs"
    client = OpenAI(api_key=os.getenv("EACHLABS_API_KEY"), base_url=EACHLABS_BASE_URL)
    MODEL = os.getenv("MODEL_NAME", "openai/gpt-5.4-nano")
else:
    PROVIDER = "openai"
    client = OpenAI()
    MODEL = os.getenv("MODEL_NAME", "gpt-5.4-nano")

print(f"LLM provider: {PROVIDER}, model: {MODEL}", flush=True)


def safety_identifier(session_id):
    """each::labs requires a stable, pseudonymous id per visitor on every request."""
    return hashlib.sha256(f"digital-twin:{session_id}".encode()).hexdigest()[:32]


def complete(messages, session_id="anonymous", **kwargs):
    if PROVIDER == "eachlabs":
        kwargs["extra_body"] = {"safety_identifier": safety_identifier(session_id)}
    return client.chat.completions.create(model=MODEL, messages=messages, **kwargs)
