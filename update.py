"""Copies the JSON files published on pqcstatus.dev into this repository.

    python update.py

Writes data/*.json as published, and runs/<run time>.jsonl for the latest
endpoint run: one line per hostname. A run file is never rewritten.
Standard library only.
"""

import json
import sys
import urllib.request
from pathlib import Path

SITE = "https://pqcstatus.dev/data/"
FILES = ["current.json", "runs.json", "changes.json", "timeline.json", "runtimes.json", "sdks.json", "sdk-runs.json",
         "sdk-changes.json", "pq-settings.json"]
FIELDS = ["host", "service", "region", "variants", "status", "hybrid_attempts", "attempts", "group", "fallback",
          "hybrid_only", "p384", "tls_version", "leaf_key", "error"]


def run_name(run_id: str) -> str:
    """2026-12-11T04:01:04+00:00 -> 2026-12-11T040104Z"""
    return run_id[:19].replace(":", "") + "Z"


def run_lines(rows: list[dict]) -> str:
    return "".join(json.dumps({k: r.get(k) for k in FIELDS}) + "\n" for r in sorted(rows, key=lambda r: r["host"]))


def write_run(root: Path, run_id: str, rows: list[dict]) -> bool:
    path = root / "runs" / f"{run_name(run_id)}.jsonl"
    if path.exists():
        return False
    path.parent.mkdir(exist_ok=True)
    path.write_text(run_lines(rows))
    return True


def fetch(name: str) -> bytes:
    req = urllib.request.Request(SITE + name, headers={"User-Agent": "pqcstatus-data"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def main() -> None:
    root = Path(__file__).resolve().parent
    # Everything is fetched and parsed before anything is written.
    files = {name: fetch(name) for name in FILES}
    parsed = {name: json.loads(body) for name, body in files.items()}
    current = parsed["current.json"]
    if not current["endpoints"]:
        sys.exit("current.json has no endpoints")
    (root / "data").mkdir(exist_ok=True)
    for name, body in files.items():
        (root / "data" / name).write_bytes(body)
    new = write_run(root, current["run_started_at"], current["endpoints"])
    print(f"run {current['run_started_at']}: {'added' if new else 'already present'}")


if __name__ == "__main__":
    main()
