"""Offline tests for curated_endpoint.py. They start a local stand-in server and never contact Klique.

Run from this folder:  python -B -m unittest -v test_curated_endpoint.py
"""
from __future__ import annotations

import io
import json
import threading
import unittest
from contextlib import redirect_stdout
from http.server import BaseHTTPRequestHandler, HTTPServer

import curated_endpoint as ce

TOKEN = "test-token-not-a-real-credential"


class _FakeVLLM(BaseHTTPRequestHandler):
    def log_message(self, *args):  # keep test output quiet
        pass

    def _send(self, status: int, payload: dict) -> None:
        data = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _authorized(self) -> bool:
        if self.headers.get("Authorization") == f"Bearer {TOKEN}":
            return True
        self._send(401, {"error": "unauthorized"})
        return False

    def do_GET(self):
        if not self._authorized():
            return
        if self.path == "/v1/models":
            self._send(200, {"data": [{"id": "qwen3.8-27b", "max_model_len": 65536}]})
        else:
            self._send(404, {"error": "not found"})

    def do_POST(self):
        if not self._authorized():
            return
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        self.server.last_body = body
        message = {"role": "assistant", "content": "hello", "reasoning": "thinking it over"}
        if body.get("tools"):
            message = {"role": "assistant", "content": None, "tool_calls": [
                {"id": "call-1", "type": "function",
                 "function": {"name": body["tools"][0]["function"]["name"], "arguments": "{}"}}]}
        self._send(200, {"model": body["model"], "choices": [{"message": message, "finish_reason": "stop"}],
                         "usage": {"prompt_tokens": 5, "completion_tokens": 2}})


class EndpointTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(("127.0.0.1", 0), _FakeVLLM)
        threading.Thread(target=cls.server.serve_forever, daemon=True).start()
        cls.url = f"http://127.0.0.1:{cls.server.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def test_connect_adds_v1_and_hides_token(self):
        ep = ce.connect(self.url + "/", TOKEN)
        self.assertTrue(ep.base_url.endswith("/v1"))
        self.assertNotIn(TOKEN, repr(ep))
        out = io.StringIO()
        with redirect_stdout(out):
            ep.describe()
        self.assertNotIn(TOKEN, out.getvalue())
        self.assertIn(TOKEN[:8], out.getvalue())

    def test_models_and_chat(self):
        ep = ce.connect(self.url, TOKEN)
        models = ep.models()
        self.assertEqual(models[0]["id"], "qwen3.8-27b")
        reply = ep.chat("qwen3.8-27b", [{"role": "user", "content": "hi"}], max_tokens=8,
                        chat_template_kwargs={"enable_thinking": False})
        self.assertEqual(reply["choices"][0]["message"]["content"], "hello")
        self.assertEqual(self.server.last_body["max_tokens"], 8)
        self.assertEqual(self.server.last_body["chat_template_kwargs"], {"enable_thinking": False})
        out = io.StringIO()
        with redirect_stdout(out):
            ce.show(reply)
        self.assertIn("hello", out.getvalue())
        self.assertIn("thinking it over", out.getvalue())

    def test_tool_call_is_shown(self):
        ep = ce.connect(self.url, TOKEN)
        tools = [{"type": "function", "function": {"name": "get_queue_status", "parameters": {"type": "object"}}}]
        reply = ep.chat("m", [{"role": "user", "content": "hi"}], tools=tools)
        out = io.StringIO()
        with redirect_stdout(out):
            ce.show(reply)
        self.assertIn("get_queue_status", out.getvalue())
        self.assertIn("(empty content)", out.getvalue())

    def test_bad_token_raises_endpoint_error(self):
        ep = ce.connect(self.url, "wrong")
        with self.assertRaises(ce.EndpointError) as caught:
            ep.models()
        self.assertEqual(caught.exception.status, 401)

    def test_url_validation(self):
        with self.assertRaises(ValueError):
            ce.normalize_base_url("  ")
        with self.assertRaises(ValueError):
            ce.normalize_base_url("example.com/v1")
        self.assertEqual(ce.normalize_base_url("https://h/x/v1/"), "https://h/x/v1")


class CatalogTests(unittest.TestCase):
    def test_every_app_has_one_default(self):
        for app in ("Gemma", "GLM", "Nemotron", "Qwen"):
            self.assertEqual(sum(p["default"] for p in ce.presets_for(app)), 1, app)

    def test_fits(self):
        qwen = ce.presets_for("Qwen")[0]
        self.assertTrue(ce.fits(qwen, gpus=1, vram_per_gpu_gb=48))
        self.assertFalse(ce.fits(qwen, gpus=1, vram_per_gpu_gb=24))
        lightning = ce.presets_for("Nemotron")[0]
        self.assertTrue(ce.fits(lightning, gpus=4, vram_per_gpu_gb=24))
        self.assertFalse(ce.fits(lightning, gpus=1, vram_per_gpu_gb=96))
        glm = ce.presets_for("GLM")[0]
        self.assertFalse(ce.fits(glm, gpus=4, vram_per_gpu_gb=80))
        self.assertTrue(ce.fits(glm, gpus=8, vram_per_gpu_gb=80))

    def test_lookup_and_table(self):
        self.assertEqual(ce.preset_for_served_name("gemma-3-27b-it")["context"], 32768)
        self.assertIsNone(ce.preset_for_served_name("something-else"))
        out = io.StringIO()
        with redirect_stdout(out):
            ce.print_catalog()
        self.assertEqual(len(out.getvalue().strip().splitlines()), len(ce.PRESETS) + 1)
        self.assertIn("not stated", out.getvalue())


if __name__ == "__main__":
    unittest.main()
