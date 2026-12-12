"""Tests for automated turn-latency logging and summaries."""

from __future__ import annotations

import asyncio
import json
from argparse import Namespace
from types import SimpleNamespace

import pytest
from pipecat.frames.frames import BotStartedSpeakingFrame, VADUserStoppedSpeakingFrame
from pipecat.observers.base_observer import FramePushed
from pipecat.observers.user_bot_latency_observer import (
    LatencyBreakdown,
    MeasuredFrom,
    TTFBBreakdownMetrics,
)
from pipecat.processors.frame_processor import FrameDirection

from voice_agent.cli import build_parser, cmd_latency
from voice_agent.latency import (
    LATENCY_EVENT,
    TranscriptLatencyObserver,
    expand_transcript_paths,
    load_latency_values,
    summarize_latencies,
)
from voice_agent.transcript import TranscriptLogger, read_transcript


def test_latency_observer_writes_metric_to_transcript(tmp_path):
    transcript = TranscriptLogger("session-1", tmp_path)
    observer = TranscriptLatencyObserver(transcript, time_source=lambda: 5.0)
    source = SimpleNamespace(name="transport")
    destination = SimpleNamespace(name="stt")

    async def emit_latency():
        await observer.on_push_frame(
            FramePushed(
                source=source,
                destination=destination,
                frame=VADUserStoppedSpeakingFrame(timestamp=4.8, stop_secs=0.2),
                direction=FrameDirection.DOWNSTREAM,
                timestamp=0,
            )
        )
        await observer.on_push_frame(
            FramePushed(
                source=source,
                destination=destination,
                frame=BotStartedSpeakingFrame(),
                direction=FrameDirection.DOWNSTREAM,
                timestamp=0,
            )
        )
        await observer.cleanup()

    asyncio.run(emit_latency())

    records = read_transcript(transcript.path)
    assert len(records) == 1
    assert records[0]["session"] == "session-1"
    assert records[0]["role"] == "metric"
    assert records[0]["event"] == LATENCY_EVENT
    assert records[0]["latency_s"] == 0.4


@pytest.mark.parametrize("value", [-0.1, float("nan"), float("inf"), True])
def test_transcript_rejects_invalid_latency(tmp_path, value):
    transcript = TranscriptLogger("session-1", tmp_path)

    with pytest.raises(ValueError, match="latency_seconds"):
        transcript.write_latency(value)


def test_latency_observer_writes_per_service_ttfb(tmp_path):
    transcript = TranscriptLogger("session-1", tmp_path)
    observer = TranscriptLatencyObserver(transcript)
    breakdown = LatencyBreakdown(
        measured_from=MeasuredFrom.USER_SILENCE,
        ttfb=[
            TTFBBreakdownMetrics(
                processor="OpenAILLMService#0",
                model="gpt-4.1-mini",
                start_time=10.0,
                duration_secs=0.31,
            )
        ],
    )

    async def emit_breakdown():
        await observer._call_event_handler("on_latency_breakdown", breakdown)
        await observer.cleanup()

    asyncio.run(emit_breakdown())

    records = read_transcript(transcript.path)
    assert len(records) == 1
    assert records[0]["event"] == "service_ttfb"
    assert records[0]["processor"] == "OpenAILLMService#0"
    assert records[0]["model"] == "gpt-4.1-mini"
    assert records[0]["ttfb_s"] == 0.31


def test_latency_observer_skips_greeting_ttfb(tmp_path):
    transcript = TranscriptLogger("session-1", tmp_path)
    observer = TranscriptLatencyObserver(transcript)
    breakdown = LatencyBreakdown(
        measured_from=MeasuredFrom.CLIENT_CONNECTED,
        ttfb=[
            TTFBBreakdownMetrics(
                processor="OpenAILLMService#0",
                model="gpt-4.1-mini",
                start_time=10.0,
                duration_secs=0.31,
            )
        ],
    )

    async def emit_breakdown():
        await observer._call_event_handler("on_latency_breakdown", breakdown)
        await observer.cleanup()

    asyncio.run(emit_breakdown())

    assert not transcript.path.exists()


def test_expand_transcript_paths_expands_and_deduplicates(tmp_path):
    first = tmp_path / "transcript-a.jsonl"
    second = tmp_path / "transcript-b.jsonl"
    first.touch()
    second.touch()

    paths = expand_transcript_paths([str(tmp_path / "transcript-*.jsonl"), str(first)])

    assert paths == [first, second]


def test_expand_transcript_paths_reports_missing_pattern(tmp_path):
    with pytest.raises(FileNotFoundError, match="không tìm thấy"):
        expand_transcript_paths([str(tmp_path / "missing-*.jsonl")])


def test_load_latency_values_ignores_conversation_rows(tmp_path):
    path = tmp_path / "transcript.jsonl"
    path.write_text(
        json.dumps({"role": "user", "text": "Câu hỏi"})
        + "\n"
        + json.dumps({"event": LATENCY_EVENT, "latency_s": 0.8})
        + "\n",
        encoding="utf-8",
    )

    assert load_latency_values([path]) == [0.8]


def test_load_latency_values_rejects_invalid_metric(tmp_path):
    path = tmp_path / "transcript.jsonl"
    path.write_text(
        json.dumps({"event": LATENCY_EVENT, "latency_s": float("nan")}) + "\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="latency_s"):
        load_latency_values([path])


def test_summarize_latencies_uses_nearest_rank_p90():
    average, p90 = summarize_latencies([0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0])

    assert average == pytest.approx(0.55)
    assert p90 == pytest.approx(0.9)


def test_summarize_latencies_requires_measurements():
    with pytest.raises(ValueError, match="chưa có phép đo"):
        summarize_latencies([])


def test_latency_cli_prints_average_and_p90(tmp_path, capsys):
    path = tmp_path / "transcript.jsonl"
    path.write_text(
        json.dumps({"event": LATENCY_EVENT, "latency_s": 0.4})
        + "\n"
        + json.dumps({"event": LATENCY_EVENT, "latency_s": 0.8})
        + "\n",
        encoding="utf-8",
    )

    assert cmd_latency(Namespace(paths=[str(path)])) == 0
    output = capsys.readouterr().out
    assert "trung bình=0.600s" in output
    assert "p90=0.800s" in output


def test_latency_subcommand_accepts_transcript_glob():
    args = build_parser().parse_args(["latency", "logs/transcript-*.jsonl"])

    assert args.command == "latency"
    assert args.paths == ["logs/transcript-*.jsonl"]
