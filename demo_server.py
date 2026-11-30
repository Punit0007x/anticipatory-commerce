"""AgentX PS1 — Artisan storefront workbench.

Run:
    python3 demo_server.py
Open http://localhost:8765 (or PORT=8766 python3 demo_server.py).
"""
import json
import os
import random
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from agent import Agent
from evaluate import BaselineAgent, run, summarise
from search import load_catalogue, search
from storefront_ui import HTML_PAGE

ROOT = Path(__file__).resolve().parent
CATALOGUE_LIST = load_catalogue(ROOT / "catalogue.csv")
CATALOGUE = {p["product_id"]: p for p in CATALOGUE_LIST}
CATEGORIES = sorted({p["category"] for p in CATALOGUE_LIST})
BRANDS = sorted({p["brand"] for p in CATALOGUE_LIST})
COLOURS = sorted({p["colour"] for p in CATALOGUE_LIST})

with open(ROOT / "dev.jsonl", encoding="utf-8") as _fh:
    DEV_REQUESTS = [json.loads(line) for line in _fh if line.strip()]

_BENCH_CACHE = {}


class DemoTools:
    def __init__(self):
        self.searches = 0

    def search(self, query="", filters=None, k=10):
        self.searches += 1
        return search(query, filters, k)

    def record_search(self, n=1):
        self.searches += n


def simulate_request(text, max_searches=4, include_shelf=False):
    tools = DemoTools()
    agent = Agent(tools, max_searches=max_searches)
    agent.start("demo")
    steps = []
    for word in text.split():
        out = agent.observe(word) or {}
        filters, state = agent._parse()
        clean = {k: v for k, v in filters.items() if v is not None}

        candidates = []
        cand_total = len(CATALOGUE_LIST)
        if include_shelf and clean:
            all_hits = search(" ".join(agent.raw_words), clean, k=200)
            cand_total = len(all_hits)
            candidates = all_hits[:4]

        steps.append({
            "word": word,
            "filters": out.get("filters", filters),
            "confidence": out.get("confidence", 0.0),
            "commit": out.get("commit"),
            "searches": tools.searches,
            "pending_correction": state["pending_correction"],
            "incomplete_tail": state["incomplete_tail"],
            "closing_tail": state["closing_tail"],
            "candidates": candidates,
            "candidate_total": cand_total,
        })
    final_id = agent.finish() or agent.committed_id
    return {
        "steps": steps,
        "final_id": final_id,
        "final_product": CATALOGUE.get(final_id),
        "total_searches": tools.searches,
    }


def run_benchmark_payload(max_searches=4, force=False):
    if not force and max_searches in _BENCH_CACHE:
        return _BENCH_CACHE[max_searches]

    class ConfiguredAgent(Agent):
        def __init__(self, tools):
            super().__init__(tools, max_searches=max_searches)

    res, _ = run(ConfiguredAgent, DEV_REQUESTS)
    base_res, _ = run(BaselineAgent, DEV_REQUESTS)

    by_tag = []
    baseline_by_tag = {}
    for tag in ["plain", "correction", "late_constraint", "code_mixed"]:
        rows = [r for r in res if (tag in r["tags"]) or (tag == "plain" and not r["tags"])]
        b_rows = [r for r in base_res if (tag in r["tags"]) or (tag == "plain" and not r["tags"])]
        if rows:
            by_tag.append({"tag": tag, **summarise(rows)})
        if b_rows:
            baseline_by_tag[tag] = summarise(b_rows)

    text_map = {r["id"]: r["text"] for r in DEV_REQUESTS}
    compact_rows = [
        {
            "id": r["id"],
            "tags": r["tags"],
            "early_words": r["early_words"],
            "searches": r["searches"],
            "score": r["score"],
            "text": text_map[r["id"]],
        }
        for r in res
    ]
    payload = {
        "agent": summarise(res),
        "baseline": summarise(base_res),
        "by_tag": by_tag,
        "baseline_by_tag": baseline_by_tag,
        "rows": compact_rows,
    }
    _BENCH_CACHE[max_searches] = payload
    return payload


class Handler(BaseHTTPRequestHandler):
    def _send_json(self, obj):
        body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        parsed = urlparse(self.path)
        qs = parse_qs(parsed.query)

        if parsed.path == "/":
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Cache-Control", "no-store, max-age=0")
            self.end_headers()
            self.wfile.write(HTML_PAGE.encode("utf-8"))
            return

        if parsed.path in ("/api/simulate", "/simulate"):
            text = qs.get("text", [""])[0]
            max_s = int(qs.get("max_searches", ["4"])[0])
            shelf = qs.get("shelf", ["0"])[0] == "1"
            self._send_json(simulate_request(text, max_searches=max_s, include_shelf=shelf))
            return

        if parsed.path == "/api/dev-sample":
            sample = random.choice(DEV_REQUESTS)
            self._send_json({"id": sample["id"], "text": sample["text"], "tags": sample["tags"]})
            return

        if parsed.path == "/api/benchmark":
            max_s = int(qs.get("max_searches", ["4"])[0])
            force = qs.get("force", ["0"])[0] == "1"
            self._send_json(run_benchmark_payload(max_searches=max_s, force=force))
            return

        if parsed.path == "/api/catalogue-meta":
            self._send_json({"categories": CATEGORIES, "brands": BRANDS, "colours": COLOURS})
            return

        if parsed.path == "/api/catalogue":
            flt = {}
            for k in ("category", "brand", "colour"):
                v = qs.get(k, [""])[0]
                if v:
                    flt[k] = v
            mp = qs.get("max_price", [""])[0]
            if mp.isdigit():
                flt["max_price"] = int(mp)
            hits = search("", flt, k=2000)
            self._send_json({"total": len(hits), "items": hits[:60]})
            return

        self.send_response(404)
        self.end_headers()

    def do_POST(self):
        parsed = urlparse(self.path)
        if parsed.path == "/api/stt":
            import subprocess, tempfile, shutil, time
            clen = int(self.headers.get("Content-Length", 0))
            audio_bytes = self.rfile.read(clen) if clen else b""
            ts = int(time.time() * 1000)
            tmp_webm = f"/tmp/agentx_stt_{ts}.webm"
            tmp_wav  = f"/tmp/agentx_stt_{ts}.wav"
            try:
                with open(tmp_webm, "wb") as f:
                    f.write(audio_bytes)
                # Try afconvert first (handles WAV/AIFF natively on macOS)
                r = subprocess.run(
                    ["/usr/bin/afconvert", "-f", "WAVE", "-d", "LEI16@16000", tmp_webm, tmp_wav],
                    capture_output=True, timeout=15
                )
                if r.returncode != 0:
                    # afconvert can't handle WebM — try ffmpeg if available
                    ffmpeg = shutil.which("ffmpeg")
                    if ffmpeg:
                        subprocess.run(
                            [ffmpeg, "-y", "-i", tmp_webm, "-ar", "16000", "-ac", "1", tmp_wav],
                            capture_output=True, timeout=15, check=True
                        )
                    else:
                        # Last resort: pass raw file directly to stt_mac
                        tmp_wav = tmp_webm
                stt_bin = str(ROOT / "stt_mac")
                result = subprocess.run(
                    [stt_bin, tmp_wav, "en-IN"],
                    capture_output=True, text=True, timeout=20
                )
                if result.returncode == 0:
                    out = result.stdout.strip()
                    try:
                        data = json.loads(out)
                    except Exception:
                        data = {"text": out}
                    self._send_json({"text": data.get("text", ""), "error": data.get("error")})
                else:
                    self._send_json({"text": "", "error": result.stderr.strip() or "stt_mac failed"})
            except Exception as ex:
                self._send_json({"text": "", "error": str(ex)})
            finally:
                for p in (tmp_webm, tmp_wav):
                    try:
                        import os as _os
                        _os.unlink(p)
                    except Exception:
                        pass
            return
        self.send_response(404)
        self.end_headers()

    def log_message(self, format, *args):
        return


def main():
    port = int(os.environ.get("PORT", "8765"))
    # Warm cache for default budget=4 so initial page load is instant
    run_benchmark_payload(max_searches=4)
    print(f"AgentX PS1 Studio running at http://localhost:{port}")
    HTTPServer(("127.0.0.1", port), Handler).serve_forever()


if __name__ == "__main__":
    main()
