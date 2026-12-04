"""Report candidate near-silence intervals in the first audio track."""

import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess


EVENT = re.compile(r"\bsilence_(start|end):\s*(-?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?)")


def scan(media, threshold_dbfs, minimum_ms):
    """Return intervals relative to the first audio timestamp."""
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise RuntimeError("Install FFmpeg or add it to PATH.")
    audio_filter = (
        f"asetpts=PTS-STARTPTS,"
        f"silencedetect=noise={threshold_dbfs:g}dB:d={minimum_ms / 1000:g}"
    )
    result = subprocess.run(
        [
            ffmpeg, "-hide_banner", "-nostats", "-loglevel", "info", "-xerror",
            "-i", str(media), "-map", "0:a:0", "-af", audio_filter,
            "-f", "null", "-",
        ],
        capture_output=True,
        encoding="utf-8",
        errors="replace",
    )
    if result.returncode:
        tail = "\n".join(result.stderr.splitlines()[-8:])
        raise RuntimeError(f"Audio scan failed:\n{tail}")

    intervals = []
    start = None
    for kind, value in EVENT.findall(result.stderr):
        position = float(value)
        if kind == "start":
            start = position
        elif start is not None:
            intervals.append(
                {
                    "start_seconds": round(start, 6),
                    "end_seconds": round(position, 6),
                    "duration_ms": round((position - start) * 1000, 2),
                }
            )
            start = None

    return {
        "media": str(media),
        "time_origin": "first audio timestamp",
        "threshold_dbfs": threshold_dbfs,
        "minimum_ms": minimum_ms,
        "candidate_count": len(intervals),
        "intervals": intervals,
    }


def main():
    parser = argparse.ArgumentParser(
        description="Find near-silence candidates. Legitimate pauses may be included."
    )
    parser.add_argument("media", type=Path, help="Audio or video file")
    parser.add_argument("--threshold-dbfs", default=-80, type=float)
    parser.add_argument("--minimum-ms", default=60, type=float)
    args = parser.parse_args()
    if not args.media.is_file():
        parser.error(f"File not found: {args.media}")
    if not -150 <= args.threshold_dbfs <= 0:
        parser.error("--threshold-dbfs must be between -150 and 0")
    if not 0 < args.minimum_ms < float("inf"):
        parser.error("--minimum-ms must be positive and finite")

    try:
        print(json.dumps(scan(args.media, args.threshold_dbfs, args.minimum_ms), indent=2))
    except RuntimeError as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
