"""Shared client and preset catalog for the Section 14 curated-model notebooks.

The four model notebooks (14b-14e) call an OpenAI-compatible endpoint that a
Klique built-in model app serves through the AI Application Gateway. This module
keeps the connection code in one place so each notebook can focus on its model.

Nothing here launches, stops, or changes anything on Klique. It only sends the
HTTP requests a notebook asks for.

Settings, read from the environment first and then from the root ``.env``:

    KLIQUE_CURATED_BASE_URL   Endpoint URL of the curated model instance
    KLIQUE_GATEWAY_TOKEN      AI Application Gateway token (same one as Section 01)

A missing value is asked for at a prompt; the token prompt hides what you type.
"""
from __future__ import annotations

import os
from dataclasses import dataclass, field
from getpass import getpass
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
ENV_PATH = ROOT / ".env"

# Snapshot of the documented presets (klique.ai docs, December 2026).
# None means the docs page does not state the value. The launch form and the
# endpoint's own /v1/models reply are authoritative; 14a shows how to compare.
PRESETS = [
    {"app": "Gemma", "version": "Gemma 4 31B Instruct (FP8)", "default": True,
     "repo": "RedHatAI/gemma-4-31B-it-FP8-dynamic", "served_name": "gemma-4-31b-it",
     "gpus": 1, "total_vram_gb": 48, "context": 16384,
     "tool_calling": True, "reasoning": True, "gated": False},
    {"app": "Gemma", "version": "Gemma 3 27B Instruct (FP8)", "default": False,
     "repo": "RedHatAI/gemma-3-27b-it-FP8-dynamic", "served_name": "gemma-3-27b-it",
     "gpus": 1, "total_vram_gb": 48, "context": 32768,
     "tool_calling": False, "reasoning": None, "gated": True},
    {"app": "GLM", "version": "GLM 5.3 Flash (FP8, MoE)", "default": True,
     "repo": None, "served_name": None,
     "gpus": 8, "total_vram_gb": 640, "context": None,
     "tool_calling": None, "reasoning": None, "gated": False},
    {"app": "Nemotron", "version": "Nemotron 3.5 Lightning (BF16)", "default": True,
     "repo": "nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16",
     "served_name": "nemotron-3.5-lightning-30b-a3b",
     "gpus": 4, "total_vram_gb": 96, "context": None,
     "tool_calling": True, "reasoning": True, "gated": False},
    {"app": "Nemotron", "version": "Nemotron 3 Nano 30B-A3B (FP8)", "default": False,
     "repo": "nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-FP8",
     "served_name": "nemotron-3-nano-30b-a3b",
     "gpus": 1, "total_vram_gb": 48, "context": 65536,
     "tool_calling": True, "reasoning": True, "gated": False},
    {"app": "Qwen", "version": "Qwen3.8 27B Instruct (FP8)", "default": True,
     "repo": "Qwen/Qwen3.8-27B-FP8", "served_name": "qwen3.8-27b",
     "gpus": 1, "total_vram_gb": 48, "context": 65536,
     "tool_calling": True, "reasoning": True, "gated": False},
    {"app": "Qwen", "version": "Qwen3 30B-A3B (FP8, MoE)", "default": False,
     "repo": "Qwen/Qwen3-30B-A3B-FP8", "served_name": "qwen3-30b-a3b",
     "gpus": 1, "total_vram_gb": 48, "context": None,
     "tool_calling": True, "reasoning": True, "gated": False},
]


def presets_for(app: str) -> list[dict]:
    """Return the documented presets of one app, for example ``presets_for("Qwen")``."""
    return [p for p in PRESETS if p["app"].lower() == app.lower()]


def fits(preset: dict, gpus: int, vram_per_gpu_gb: float) -> bool:
    """True when a queue's machine meets a preset's documented GPU requirement."""
    return gpus >= preset["gpus"] and gpus * vram_per_gpu_gb >= preset["total_vram_gb"]


def preset_for_served_name(name: str) -> dict | None:
    """Find the documented preset whose served model name matches ``name``."""
    for preset in PRESETS:
        if preset["served_name"] and preset["served_name"] == name:
            return preset
    return None


def _mark(value) -> str:
    return "not stated" if value is None else ("yes" if value is True else "no" if value is False else str(value))


def print_catalog(presets: list[dict] | None = None) -> None:
    """Print the preset snapshot as a plain-text table."""
    rows = presets if presets is not None else PRESETS
    print(f"{'App':<9} {'Version':<31} {'GPUs':>4} {'VRAM GB':>7} {'Context':>10} {'Tools':>10} {'Reasoning':>10}  Served as")
    for p in rows:
        print(f"{p['app']:<9} {p['version']:<31} {p['gpus']:>4} {p['total_vram_gb']:>7} "
              f"{_mark(p['context']):>10} {_mark(p['tool_calling']):>10} {_mark(p['reasoning']):>10}  "
              f"{_mark(p['served_name'])}")


class EndpointError(RuntimeError):
    """An HTTP error from the endpoint, with the status code and the start of the body."""

    def __init__(self, status: int, body: str):
        self.status = status
        self.body = body
        super().__init__(f"HTTP {status}: {body[:300]}")


def read_env(path: Path = ENV_PATH) -> dict[str, str]:
    """Read KEY=VALUE lines from a .env file. A missing file gives an empty dict."""
    values: dict[str, str] = {}
    if not path.exists():
        return values
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            key, value = line.split("=", 1)
            values[key.strip()] = value.strip()
    return values


def normalize_base_url(url: str) -> str:
    """Strip whitespace and trailing slashes, and make the URL end in /v1."""
    url = url.strip().rstrip("/")
    if not url:
        raise ValueError("The endpoint URL is empty.")
    if not url.startswith(("http://", "https://")):
        raise ValueError("The endpoint URL must start with https:// (or http://).")
    return url if url.endswith("/v1") else url + "/v1"


@dataclass
class Endpoint:
    """One curated model endpoint and the gateway token that calls it."""

    base_url: str
    token: str = field(repr=False)
    timeout: float = 120.0

    @property
    def _headers(self) -> dict[str, str]:
        return {"Authorization": f"Bearer {self.token}", "Content-Type": "application/json"}

    def describe(self) -> None:
        """Print the endpoint and only the first characters of the token."""
        print(f"Endpoint: {self.base_url}")
        print(f"Token:    {self.token[:8]}...")

    def models(self) -> list[dict]:
        """Return the model cards the endpoint serves (GET /v1/models)."""
        response = requests.get(f"{self.base_url}/models", headers=self._headers, timeout=self.timeout)
        if not response.ok:
            raise EndpointError(response.status_code, response.text)
        return response.json()["data"]

    def chat(self, model: str, messages: list[dict], **params) -> dict:
        """Send one chat completion and return the full JSON reply.

        Extra keyword arguments go into the request body unchanged, for example
        ``max_tokens=256``, ``tools=[...]`` or ``chat_template_kwargs={...}``.
        """
        body = {"model": model, "messages": messages, **params}
        response = requests.post(f"{self.base_url}/chat/completions", headers=self._headers,
                                 json=body, timeout=self.timeout)
        if not response.ok:
            raise EndpointError(response.status_code, response.text)
        return response.json()


def connect(base_url: str | None = None, token: str | None = None) -> Endpoint:
    """Build an Endpoint from arguments, the environment, the root .env, or a prompt."""
    env = read_env()
    base_url = base_url or os.environ.get("KLIQUE_CURATED_BASE_URL") or env.get("KLIQUE_CURATED_BASE_URL")
    if not base_url:
        base_url = input("Curated model endpoint URL: ")
    token = token or os.environ.get("KLIQUE_GATEWAY_TOKEN") or env.get("KLIQUE_GATEWAY_TOKEN")
    if not token:
        token = getpass("AI Application Gateway token: ")
    token = token.strip()
    if not token:
        raise ValueError("The gateway token is empty.")
    return Endpoint(normalize_base_url(base_url), token)


def reasoning_of(message: dict) -> str:
    """Return a reply message's thinking text, under either field name vLLM has used."""
    return message.get("reasoning") or message.get("reasoning_content") or ""


def show(reply: dict) -> None:
    """Print the answer, any thinking, the finish reason, and the token usage of a reply."""
    choice = reply["choices"][0]
    message = choice["message"]
    thinking = reasoning_of(message)
    if thinking:
        print(f"Thinking ({len(thinking)} characters):\n{thinking[:400]}{'...' if len(thinking) > 400 else ''}\n")
    print(f"Answer:\n{message.get('content') or '(empty content)'}\n")
    for call in message.get("tool_calls") or []:
        print(f"Tool call: {call['function']['name']}({call['function']['arguments']})")
    usage = reply.get("usage") or {}
    print(f"Finish reason: {choice.get('finish_reason')} | model: {reply.get('model')} | "
          f"prompt tokens: {usage.get('prompt_tokens')} | completion tokens: {usage.get('completion_tokens')}")
