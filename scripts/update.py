#!/usr/bin/env python3
"""Fetch OpenRouter's public model list and regenerate the free-models table.

Stdlib only, no API key needed (the model catalogue is public).

Writes:
  - data/free-models.json : machine-readable list of currently free models
  - README.md             : refreshes the table between the FREE-MODELS markers

A model counts as free when both its prompt and completion prices are 0.
"""
import json
import os
import sys
import urllib.request
from datetime import datetime, timezone

API = "https://openrouter.ai/api/v1/models"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
README = os.path.join(ROOT, "README.md")
DATA = os.path.join(ROOT, "data", "free-models.json")
START = "<!-- FREE-MODELS-START -->"
END = "<!-- FREE-MODELS-END -->"


def is_free(model):
    pricing = model.get("pricing") or {}
    try:
        return float(pricing.get("prompt", "1")) == 0 and float(
            pricing.get("completion", "1")
        ) == 0
    except (TypeError, ValueError):
        return False


def fmt_ctx(n):
    if not n:
        return "-"
    if n >= 1_000_000:
        return f"{n / 1_000_000:.2f}".rstrip("0").rstrip(".") + "M"
    if n >= 10_000:
        return f"{round(n / 1000)}K"
    if n >= 1_000:
        return f"{n / 1000:.1f}".rstrip("0").rstrip(".") + "K"
    return str(n)


def fetch_catalogue():
    local = os.environ.get("OPENROUTER_MODELS_FILE")
    if local:  # offline mode, handy for tests: parse a saved API response
        with open(local, encoding="utf-8") as f:
            return json.load(f)
    last_err = None
    for attempt in range(3):
        try:
            req = urllib.request.Request(
                API, headers={"User-Agent": "free-llm-tracker/1.0"}
            )
            with urllib.request.urlopen(req, timeout=60) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except Exception as err:  # truncated reads happen; retry a couple of times
            last_err = err
            print(f"fetch attempt {attempt + 1} failed: {err}", file=sys.stderr)
    raise RuntimeError(f"could not fetch {API}: {last_err}")


def main():
    payload = fetch_catalogue()

    models = [m for m in payload.get("data", []) if is_free(m)]
    models.sort(key=lambda m: m.get("context_length") or 0, reverse=True)

    now = datetime.now(timezone.utc)
    out = {
        "updated_at": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source": API,
        "count": len(models),
        "models": [
            {
                "id": m["id"],
                "name": m.get("name", m["id"]),
                "context_length": m.get("context_length"),
                "modality": (m.get("architecture") or {}).get("modality"),
            }
            for m in models
        ],
    }

    os.makedirs(os.path.dirname(DATA), exist_ok=True)
    with open(DATA, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
        f.write("\n")

    lines = [
        f"_Last updated: {now.strftime('%Y-%m-%d %H:%M UTC')} · "
        f"{len(models)} free models on OpenRouter_",
        "",
        "| Model | Context | Modality |",
        "| --- | --- | --- |",
    ]
    for m in out["models"]:
        lines.append(
            f"| [{m['name']}](https://openrouter.ai/{m['id']}) "
            f"| {fmt_ctx(m['context_length'])} | {m['modality'] or '-'} |"
        )
    block = "\n".join(lines)

    with open(README, encoding="utf-8") as f:
        text = f.read()
    if START not in text or END not in text:
        print("README markers missing", file=sys.stderr)
        return 1
    pre, rest = text.split(START, 1)
    _, post = rest.split(END, 1)
    text = pre + START + "\n\n" + block + "\n\n" + END + post
    with open(README, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"{len(models)} free models written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
