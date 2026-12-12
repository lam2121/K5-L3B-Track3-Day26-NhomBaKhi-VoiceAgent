"""Record and summarize user-to-bot response latency."""

from __future__ import annotations

import glob
import json
import math
import time
from collections.abc import Callable, Iterable
from pathlib import Path

from pipecat.frames.frames import (
    BotStartedSpeakingFrame,
    UserStartedSpeakingFrame,
    UserStoppedSpeakingFrame,
    VADUserStartedSpeakingFrame,
)
from pipecat.observers.base_observer import FramePushed
from pipecat.observers.user_bot_latency_observer import (
    LatencyBreakdown,
    MeasuredFrom,
    UserBotLatencyObserver,
)
from pipecat.processors.frame_processor import FrameDirection

from .transcript import TranscriptLogger

LATENCY_EVENT = "user_bot_latency"


class TranscriptLatencyObserver(UserBotLatencyObserver):
    """Persist Pipecat's VAD-anchored latency measurements to the session JSONL."""

    def __init__(
        self,
        transcript: TranscriptLogger,
        *,
        time_source: Callable[[], float] | None = None,
    ):
        clock = time_source if time_source is not None else time.time
        super().__init__(time_source=clock)
        self._clock_seconds = clock
        self._turn_released_at: float | None = None
        self._transcript = transcript
        self.event_handler("on_latency_measured")(self._write_latency)
        self.event_handler("on_latency_breakdown")(self._write_latency_breakdown)

    async def on_push_frame(self, data: FramePushed) -> None:
        # Turn release follows acoustic silence. Keep these two intervals separate.
        pair = None
        if data.direction == FrameDirection.DOWNSTREAM:
            frame = data.frame
            if isinstance(frame, (UserStartedSpeakingFrame, VADUserStartedSpeakingFrame)):
                self._turn_released_at = None
            elif isinstance(frame, UserStoppedSpeakingFrame):
                self._turn_released_at = self._clock_seconds()
            elif isinstance(frame, BotStartedSpeakingFrame) and self._turn_released_at is not None:
                stopped, started = self._turn_released_at, self._clock_seconds()
                self._turn_released_at = None
                if started >= stopped:
                    pair = (stopped, started)
        await super().on_push_frame(data)
        if pair is not None:
            self._transcript.write_turn_frames(*pair)

    async def _write_latency(self, observer, latency_seconds: float) -> None:
        self._transcript.write_latency(latency_seconds)

    async def _write_latency_breakdown(
        self, observer, breakdown: LatencyBreakdown
    ) -> None:
        if breakdown.measured_from is not MeasuredFrom.USER_SILENCE:
            return
        for metric in breakdown.ttfb:
            self._transcript.write_ttfb(
                metric.processor,
                metric.model,
                metric.duration_secs,
            )


def expand_transcript_paths(patterns: Iterable[str | Path]) -> list[Path]:
    """Expand transcript paths and globs, preserving order without duplicates."""
    paths: list[Path] = []
    for pattern in patterns:
        matches = sorted(glob.glob(str(pattern)))
        files = [Path(match) for match in matches if Path(match).is_file()]
        if not files:
            raise FileNotFoundError(f"không tìm thấy file transcript: {pattern}")
        for path in files:
            if path not in paths:
                paths.append(path)
    return paths


def load_latency_series(paths: Iterable[Path]) -> tuple[list[float], list[float]]:
    """Collect silence-to-speech and turn-release-to-speech intervals separately."""
    silence: list[float] = []
    frames: list[float] = []
    for path in paths:
        with path.open(encoding="utf-8") as transcript:
            for line_number, line in enumerate(transcript, start=1):
                if not line.strip():
                    continue
                try:
                    record = json.loads(line)
                except json.JSONDecodeError as exc:
                    raise ValueError(f"{path}:{line_number}: JSONL không hợp lệ") from exc
                if not isinstance(record, dict):
                    raise ValueError(f"{path}:{line_number}: bản ghi phải là JSON object")
                if record.get("event") == LATENCY_EVENT:
                    values = silence
                elif record.get("event") == "turn_frames":
                    values = frames
                else:
                    continue

                value = record.get("latency_s")
                if (
                    isinstance(value, bool)
                    or not isinstance(value, (int, float))
                    or not math.isfinite(value)
                    or value < 0
                ):
                    raise ValueError(f"{path}:{line_number}: latency_s không hợp lệ")
                values.append(float(value))
    return silence, frames


def load_latency_values(paths: Iterable[Path]) -> list[float]:
    """Read the original VAD-based series, including older transcripts."""
    return load_latency_series(paths)[0]


def summarize_latencies(values: Iterable[float]) -> tuple[float, float]:
    """Return arithmetic mean and nearest-rank p90 in seconds."""
    measurements = list(values)
    if not measurements:
        raise ValueError("chưa có phép đo latency trong transcript")
    if any(
        isinstance(value, bool)
        or not isinstance(value, (int, float))
        or not math.isfinite(value)
        or value < 0
        for value in measurements
    ):
        raise ValueError("latency_s phải là số hữu hạn không âm")

    ordered = sorted(measurements)
    p90_index = math.ceil(0.9 * len(ordered)) - 1
    return math.fsum(ordered) / len(ordered), ordered[p90_index]
