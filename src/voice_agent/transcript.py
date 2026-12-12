"""Ghi transcript hội thoại ra JSONL — dùng để đánh giá (docs/EVALUATION.md)."""

from __future__ import annotations

import json
import math
import time
from pathlib import Path

from .config import PROJECT_ROOT

LOG_DIR = PROJECT_ROOT / "logs"


class TranscriptLogger:
    """Ghi transcript và metric JSONL; không lưu audio hoặc API key."""

    def __init__(self, session_id: str, log_dir: Path = LOG_DIR):
        self.session_id = session_id
        log_dir.mkdir(parents=True, exist_ok=True)
        self.path = log_dir / f"transcript-{session_id}.jsonl"

    def write(self, role: str, text: str | None, **extra: object) -> None:
        if not text:
            return
        self._append({
            "ts": round(time.time(), 3),
            "session": self.session_id,
            "role": role,
            "text": text,
            **extra,
        })

    def _append(self, record: dict) -> None:
        with self.path.open("a", encoding="utf-8") as fh:
            fh.write(json.dumps(record, ensure_ascii=False) + "\n")

    def write_turn_frames(self, stopped: float, started: float) -> None:
        """Capture the first bot speech after Pipecat releases a user turn."""
        self._append({
            "ts": round(started, 3),
            "session": self.session_id,
            "role": "metric",
            "event": "turn_frames",
            "user_stopped_ts": round(stopped, 3),
            "bot_started_ts": round(started, 3),
            "latency_s": round(started - stopped, 3),
        })

    def write_latency(self, latency_seconds: float) -> None:
        """Append one measured user-stop-to-bot-start latency event."""
        if (
            isinstance(latency_seconds, bool)
            or not isinstance(latency_seconds, (int, float))
            or not math.isfinite(latency_seconds)
            or latency_seconds < 0
        ):
            raise ValueError("latency_seconds must be a finite, non-negative number")

        record = {
            "ts": round(time.time(), 3),
            "session": self.session_id,
            "role": "metric",
            "event": "user_bot_latency",
            "latency_s": round(latency_seconds, 3),
        }
        self._append(record)

    def write_ttfb(self, processor: str, model: str | None, duration_seconds: float) -> None:
        """Append one service time-to-first-byte measurement without user text."""
        if not processor.strip():
            raise ValueError("processor must not be empty")
        if (
            isinstance(duration_seconds, bool)
            or not isinstance(duration_seconds, (int, float))
            or not math.isfinite(duration_seconds)
            or duration_seconds < 0
        ):
            raise ValueError("duration_seconds must be a finite, non-negative number")

        record = {
            "ts": round(time.time(), 3),
            "session": self.session_id,
            "role": "metric",
            "event": "service_ttfb",
            "processor": processor,
            "model": model,
            "ttfb_s": round(duration_seconds, 3),
        }
        self._append(record)


def read_transcript(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]
