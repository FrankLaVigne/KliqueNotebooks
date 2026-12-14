#!/usr/bin/env python3
"""Chat with a model endpoint served through the Klique AI Application Gateway.
Used by Sections 14-16 (the Gemma, Nemotron and Qwen built-in model apps); works with
any OpenAI-compatible endpoint. Standard library only.
Endpoint: set LLM_URL to the endpoint URL ending in /v1, or pass --url. Usage:
  python llm_test.py                      # one prompt
  python llm_test.py "your prompt here"   # prompt from the command line
  python llm_test.py --chat               # interactive chat loop
  python llm_test.py --url <base-url> ... # use another endpoint (.../v1); model name is read from it
  python llm_test.py --models               # list the models served at the endpoint, then exit
  python llm_test.py --no-think ...       # ask a thinking model (e.g. Qwen3) to skip its reasoning
  python llm_test.py --raw ...            # print text exactly as it arrives (no typewriter smoothing)
Thinking models: the reasoning is shown dimmed, then the answer. Only the answer is
kept in --chat history.
Auth: LLM_KEY env var (bearer token; GEMMA_KEY also accepted), else key.txt next to this script, or it asks. Use --login to log in with
Klique access key + secret key instead (needs KLIQUE_API_SERVER set to your API server).
"""
import base64, getpass, json, os, sys, threading, time, urllib.request, urllib.error

URL_ENV = "LLM_URL"   # llm_gateway_test.py switches this to LLM_GATEWAY_URL
BASE  = os.environ.get(URL_ENV, "").strip().rstrip("/")   # e.g. https://<host>/service/<id>/<model name>/v1
API   = os.environ.get("KLIQUE_API_SERVER", "").strip().rstrip("/")   # only used by --login
MODEL = None   # read from the endpoint's /models at startup

DIM, RESET = ("\x1b[2m", "\x1b[0m") if sys.stdout.isatty() else ("", "")
# Piped/redirected output on Windows uses a legacy code page; don't crash on characters it lacks.
if not sys.stdout.isatty():
    sys.stdout.reconfigure(errors="replace")
if os.name == "nt" and DIM:
    os.system("")   # turn on ANSI colour handling in the Windows console


def http(url, body=None, headers=None, timeout=300):
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body is not None else None,
                                 headers={"Content-Type": "application/json", **(headers or {})})
    return urllib.request.urlopen(req, timeout=timeout)


def get_token(args):
    if "--login" in args:
        if not API:
            sys.exit("--login needs KLIQUE_API_SERVER set to your Klique API server (https://...).")
        ak = input("Klique access key: ").strip()
        sk = getpass.getpass("Klique secret key: ").strip()
        basic = base64.b64encode(f"{ak}:{sk}".encode()).decode()
        with http(f"{API}/auth.login", {}, {"Authorization": f"Basic {basic}"}) as r:
            return json.load(r)["data"]["token"]
    env_key = os.environ.get("LLM_KEY") or os.environ.get("GEMMA_KEY")
    if env_key:
        return env_key.strip()
    key_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "key.txt")
    if os.path.exists(key_file):
        with open(key_file, encoding="utf-8") as f:
            key = f.read().strip()
        if key:
            return key
    return getpass.getpass("Key (input hidden): ").strip()


class Typewriter:
    """Prints text at a steady pace on a background thread.

    The Klique router (nginx) buffers the SSE stream, so text arrives in a few big
    bursts. This smooths the display only: it does not change what the model sends
    or the timing numbers. Pace is the average arrival rate since the request was
    sent (close to the model's real speed, since it generates the whole time the
    router is buffering), and speeds up to drain any backlog once the response ends.
    """
    MAX_DRAIN_S = 3.0    # once the stream ends, finish printing within about this long

    def __init__(self, t0):
        self.buf, self.lock = [], threading.Lock()
        self.t0, self.received, self.done = t0, 0, False
        self.thread = threading.Thread(target=self._run, daemon=True)
        self.thread.start()

    def feed(self, text):
        with self.lock:
            self.buf.extend(text)
            self.received += len(text)

    def feed_instant(self, text):
        """Queue text (labels, colour codes) that prints in order but takes no time."""
        with self.lock:
            self.buf.append((text,))

    def finish(self):
        with self.lock:
            self.done = True
        self.thread.join()

    def _run(self):
        drain_cps = None
        while True:
            with self.lock:
                backlog, done = len(self.buf), self.done
                item = self.buf.pop(0) if backlog else None
                elapsed = time.perf_counter() - self.t0
                received = self.received
            if item is None:
                if done:
                    return
                time.sleep(0.01)
                continue
            if isinstance(item, tuple):
                print(item[0], end="", flush=True)
                continue
            print(item, end="", flush=True)
            cps = received / max(elapsed, 0.1)
            if done:
                if drain_cps is None:   # fix the drain rate once, when the stream ends
                    drain_cps = max(cps, backlog / self.MAX_DRAIN_S)
                cps = drain_cps
            time.sleep(1 / max(cps, 5.0))


def stream_chat(token, messages, max_tokens=4096, smooth=True, think=True):
    body = {"model": MODEL, "messages": messages, "max_tokens": max_tokens,
            "stream": True, "stream_options": {"include_usage": True}}
    if not think:
        body["chat_template_kwargs"] = {"enable_thinking": False}
    t0, first, first_answer, out, usage = time.perf_counter(), None, None, [], None
    bursts, last, mode = 0, None, None   # mode: None / "think" / "answer"
    tw = Typewriter(t0) if smooth else None

    def emit(text, instant=False):
        if tw:
            (tw.feed_instant if instant else tw.feed)(text)
        else:
            print(text, end="", flush=True)

    with http(f"{BASE}/chat/completions", body, {"Authorization": f"Bearer {token}"}) as r:
        for raw in r:
            line = raw.decode("utf-8", "replace").strip()
            if not line.startswith("data:"):
                continue
            data = line[5:].strip()
            if data == "[DONE]":
                break
            chunk = json.loads(data)
            usage = chunk.get("usage") or usage
            for ch in chunk.get("choices", []):
                delta = ch.get("delta", {})
                reasoning = delta.get("reasoning") or delta.get("reasoning_content") or ""
                piece = delta.get("content") or ""
                if not (reasoning or piece):
                    continue
                now = time.perf_counter()
                if first is None:
                    first = now
                if last is None or now - last > 0.05:
                    bursts += 1   # a new network arrival, not part of the previous batch
                last = now
                if reasoning:
                    if mode is None:
                        emit(f"{DIM}{MODEL} (thinking)> ", instant=True)
                        mode = "think"
                    emit(reasoning)
                if piece:
                    if mode != "answer":
                        if mode == "think":
                            emit(f"{RESET}\n\n", instant=True)
                        emit(f"{MODEL}> ", instant=True)
                        mode, first_answer = "answer", now
                        piece = piece.lstrip("\n")
                    out.append(piece)
                    emit(piece)
    t1 = time.perf_counter()
    if mode == "think":
        emit(RESET, instant=True)   # stream ended mid-reasoning (e.g. hit max_tokens)
    if tw:
        tw.finish()
    print()
    if usage and first:
        n = usage.get("completion_tokens", 0)
        if bursts > 3:
            rate = f"{n / (t1 - first):.1f} tok/s"
        else:
            # Router delivered the answer in a few buffered bursts; only end-to-end timing is meaningful.
            rate = f"{n / max(t1 - t0, 1e-6):.1f} tok/s end-to-end (router buffered it into {bursts} burst{'s' if bursts != 1 else ''})"
        answer_at = f" | answer {first_answer - t0:.2f}s" if first_answer and first_answer != first else ""
        print(f"--- {n} tokens | first text {first - t0:.2f}s{answer_at} | {rate} | total {t1 - t0:.1f}s")
    if mode == "think":
        print(f"--- stopped while still thinking: raise max_tokens (now {max_tokens}) or use --no-think")
    return "".join(out)


KNOWN_FLAGS = {"--chat", "--login", "--models", "--no-think", "--raw"}
FLAG_ALIASES = {"--nothink": "--no-think", "--no_think": "--no-think", "--think=off": "--no-think",
                "--model": "--models", "--list-models": "--models"}


def parse_args(argv):
    global BASE
    flags, prompts, i = set(), [], 0
    while i < len(argv):
        a = argv[i]
        if a == "--url" and i + 1 < len(argv):
            BASE = argv[i + 1].rstrip("/"); i += 2; continue
        if a.startswith("--url="):
            BASE = a.split("=", 1)[1].rstrip("/")
        elif a.startswith("--"):
            flag = FLAG_ALIASES.get(a.lower(), a.lower())
            if flag not in KNOWN_FLAGS:
                sys.exit(f"Unknown option {a}. Options: {', '.join(sorted(KNOWN_FLAGS | {'--url'}))}")
            flags.add(flag)
        else:
            prompts.append(a)
        i += 1
    return flags, prompts


def main():
    global MODEL
    flags, prompts = parse_args(sys.argv[1:])
    if not BASE:
        sys.exit(f"No endpoint URL. Set {URL_ENV} or pass --url <endpoint URL ending in /v1>.")
    token = get_token(flags)
    try:
        with http(f"{BASE}/models", headers={"Authorization": f"Bearer {token}"}, timeout=30) as r:
            model_info = json.load(r)["data"]
        models = [m["id"] for m in model_info]
        if "--models" in flags:
            print(f"Endpoint: {BASE}\n")
            for m in model_info:
                ctx = m.get("max_model_len")
                details = [f"context {ctx:,} tokens" if ctx else None,
                           f"owned by {m['owned_by']}" if m.get("owned_by") else None,
                           f"base {m['root']}" if m.get("root") and m.get("root") != m["id"] else None]
                print(f"  {m['id']}" + "".join(f"  |  {d}" for d in details if d))
            print(f"\n{len(models)} model{'s' if len(models) != 1 else ''}")
            return
        MODEL = models[0]
        print(f"Connected. Models: {', '.join(models)}\n")
    except urllib.error.HTTPError as e:
        hint = {401: " (try --login with your access key + secret key)",
                404: " (route not found: the instance may have been relaunched with a new URL)"}.get(e.code, "")
        sys.exit(f"HTTP {e.code} from endpoint{hint}")

    opts = {"smooth": "--raw" not in flags, "think": "--no-think" not in flags}
    if "--chat" in flags:
        history = []
        while True:
            try:
                q = input("you> ").strip()
            except (EOFError, KeyboardInterrupt):
                print(); break
            if q in ("", "exit", "quit"):
                break
            history.append({"role": "user", "content": q})
            history.append({"role": "assistant", "content": stream_chat(token, history, **opts)})
            print()
    else:
        q = prompts[0] if prompts else "Explain what a vLLM server does, in three short sentences."
        print(f"you> {q}")
        stream_chat(token, [{"role": "user", "content": q}], **opts)


if __name__ == "__main__":
    main()
