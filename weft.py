#!/usr/bin/env python3
"""
weft — Open Humanoid Infrastructure
Minimal JSONL reader and validator for weft v0.1.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


RECORD_TYPES = {"dataset", "episode", "stream", "observation"}


class WeftError(Exception):
    """Raised when a dataset contains invalid records."""


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    records = []

    try:
        with path.open("r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                if not line.strip():
                    continue

                try:
                    record = json.loads(line)
                except json.JSONDecodeError as exc:
                    raise WeftError(
                        f"Line {line_number}: invalid JSON: {exc.msg}"
                    ) from exc

                if not isinstance(record, dict):
                    raise WeftError(
                        f"Line {line_number}: each record must be a JSON object"
                    )

                record["_line"] = line_number
                records.append(record)

    except OSError as exc:
        raise WeftError(f"Cannot read file: {exc}") from exc

    if not records:
        raise WeftError("The input file contains no records.")

    return records


def validate_records(records: list[dict[str, Any]]) -> None:
    datasets = set()
    episodes = set()
    streams = set()
    observations = set()

    for record in records:
        line = record["_line"]
        record_type = record.get("record_type")

        if record_type not in RECORD_TYPES:
            raise WeftError(
                f"Line {line}: unknown record_type '{record_type}'"
            )

        required = {
            "dataset": ["dataset_id", "schema_version"],
            "episode": ["dataset_id", "episode_id"],
            "stream": [
                "dataset_id", "episode_id", "stream_id", "stream_type"
            ],
            "observation": [
                "dataset_id", "episode_id", "stream_id",
                "observation_id", "timestamp", "data"
            ],
        }[record_type]

        for field in required:
            if field not in record:
                raise WeftError(
                    f"Line {line}: missing required field '{field}'"
                )

        dataset_id = record["dataset_id"]

        if not isinstance(dataset_id, str) or not dataset_id:
            raise WeftError(f"Line {line}: invalid dataset_id")

        if record_type == "dataset":
            if dataset_id in datasets:
                raise WeftError(
                    f"Line {line}: duplicate dataset_id '{dataset_id}'"
                )
            if record["schema_version"] != "0.1":
                raise WeftError(
                    f"Line {line}: unsupported schema_version"
                )
            datasets.add(dataset_id)

        elif record_type == "episode":
            episode_id = record["episode_id"]
            key = (dataset_id, episode_id)

            if dataset_id not in datasets:
                raise WeftError(
                    f"Line {line}: dataset '{dataset_id}' must appear first"
                )
            if not isinstance(episode_id, str) or not episode_id:
                raise WeftError(f"Line {line}: invalid episode_id")
            if key in episodes:
                raise WeftError(
                    f"Line {line}: duplicate episode_id '{episode_id}'"
                )
            episodes.add(key)

        elif record_type == "stream":
            episode_key = (dataset_id, record["episode_id"])
            stream_id = record["stream_id"]
            key = (*episode_key, stream_id)

            if episode_key not in episodes:
                raise WeftError(
                    f"Line {line}: episode must appear before its stream"
                )
            if not isinstance(stream_id, str) or not stream_id:
                raise WeftError(f"Line {line}: invalid stream_id")
            if not isinstance(record["stream_type"], str) or not record["stream_type"]:
                raise WeftError(f"Line {line}: invalid stream_type")
            if key in streams:
                raise WeftError(
                    f"Line {line}: duplicate stream_id '{stream_id}'"
                )
            streams.add(key)

        elif record_type == "observation":
            stream_key = (
                dataset_id,
                record["episode_id"],
                record["stream_id"],
            )
            observation_id = record["observation_id"]

            if stream_key not in streams:
                raise WeftError(
                    f"Line {line}: stream must appear before its observation"
                )
            if not isinstance(observation_id, str) or not observation_id:
                raise WeftError(f"Line {line}: invalid observation_id")
            if not isinstance(record["timestamp"], dict):
                raise WeftError(f"Line {line}: timestamp must be an object")
            if not isinstance(record["data"], dict):
                raise WeftError(f"Line {line}: data must be an object")

            timestamp = record["timestamp"]
            timestamp_fields = [
                "time_ns", "time_scale",
                "clock_domain_id", "clock_origin_id"
            ]

            for field in timestamp_fields:
                if field not in timestamp:
                    raise WeftError(
                        f"Line {line}: timestamp missing '{field}'"
                    )

            if not isinstance(timestamp["time_ns"], str):
                raise WeftError(
                    f"Line {line}: timestamp.time_ns must be a string"
                )
            if not timestamp["time_ns"].lstrip("-").isdigit():
                raise WeftError(
                    f"Line {line}: timestamp.time_ns must be an integer string"
                )

            if timestamp["time_scale"] not in {
                "UTC", "TAI", "MONOTONIC", "SOURCE_DEFINED"
            }:
                raise WeftError(
                    f"Line {line}: invalid timestamp.time_scale"
                )

            if observation_id in observations:
                raise WeftError(
                    f"Line {line}: duplicate observation_id '{observation_id}'"
                )
            observations.add(observation_id)


def validate_file(path: Path) -> int:
    records = load_jsonl(path)
    validate_records(records)

    print(f"Valid dataset: {path}")
    print(f"Records checked: {len(records)}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(
        prog="weft",
        description="Validate weft JSONL datasets."
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    validate_parser = subparsers.add_parser(
        "validate",
        help="Validate a JSONL dataset."
    )
    validate_parser.add_argument("input", type=Path)

    args = parser.parse_args()

    try:
        if args.command == "validate":
            return validate_file(args.input)
    except WeftError as exc:
        print(f"Validation error: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
