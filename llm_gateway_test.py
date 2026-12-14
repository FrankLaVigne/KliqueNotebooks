#!/usr/bin/env python3
"""Chat with a model through the Klique LLM Gateway instead of the instance's own URL.
The gateway URL stays the same when the vLLM instance is relaunched, unlike the
per-instance router URL that llm_test.py uses.

Same options as llm_test.py (it reuses that file, which must sit next to this one):
  python llm_gateway_test.py "your prompt here"
  python llm_gateway_test.py --chat
  python llm_gateway_test.py --models
  python llm_gateway_test.py --no-think "your prompt"
  python llm_gateway_test.py --raw ...
  python llm_gateway_test.py --url <other gateway route>/v1 ...
Route: set LLM_GATEWAY_URL to the gateway route ending in /v1, or pass --url.
Auth: LLM_GATEWAY_KEY env var, else gateway_key.txt next to this script,
else the same key as llm_test.py (LLM_KEY / key.txt), or it asks.
"""
import os

import llm_test

GATEWAY = os.environ.get("LLM_GATEWAY_URL", "").strip().rstrip("/")   # e.g. https://<gateway host>/llm/<route>/v1


def get_gateway_token(flags):
    if "--login" not in flags:
        if os.environ.get("LLM_GATEWAY_KEY"):
            return os.environ["LLM_GATEWAY_KEY"].strip()
        key_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gateway_key.txt")
        if os.path.exists(key_file):
            with open(key_file, encoding="utf-8") as f:
                key = f.read().strip()
            if key:
                return key
    return _instance_token(flags)


if __name__ == "__main__":
    llm_test.URL_ENV = "LLM_GATEWAY_URL"
    llm_test.BASE = GATEWAY                  # --url still overrides this
    _instance_token = llm_test.get_token
    llm_test.get_token = get_gateway_token
    print("Using the Klique LLM Gateway")
    llm_test.main()
