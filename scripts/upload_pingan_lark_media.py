#!/usr/bin/env python3
from __future__ import annotations

import argparse
from collections import OrderedDict
import json
from pathlib import Path
import subprocess
import sys


LARK_CLI = "/Users/bytedance/bin/lark-cli"


def load_completed(state_path: Path) -> set[str]:
    if not state_path.is_file():
        return set()
    return set(json.loads(state_path.read_text(encoding="utf-8")))


def save_completed(state_path: Path, completed: set[str]) -> None:
    state_path.write_text(
        json.dumps(sorted(completed), ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def ordered_for_insertion(items: list[dict[str, str]]) -> list[dict[str, str]]:
    by_page: OrderedDict[str, list[dict[str, str]]] = OrderedDict()
    for item in items:
        by_page.setdefault(item["page"], []).append(item)
    return [item for group in by_page.values() for item in reversed(group)]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--doc", required=True)
    parser.add_argument(
        "--manifest",
        type=Path,
        default=Path(".lark-publish/images.json"),
    )
    parser.add_argument(
        "--state",
        type=Path,
        default=Path(".lark-publish/uploaded.json"),
    )
    parser.add_argument("--skip-page", action="append", default=[])
    args = parser.parse_args()

    items = json.loads(args.manifest.read_text(encoding="utf-8"))
    items = [item for item in items if item["page"] not in args.skip_page]
    completed = load_completed(args.state)

    for item in ordered_for_insertion(items):
        file_path = item["file"]
        reference_key = f"{item['page']}\t{file_path}"
        if reference_key in completed:
            print(f"SKIP completed: {item['page']} {file_path}")
            continue

        width = "960" if item["page"] == "P15" else "820"
        command = [
            LARK_CLI,
            "docs",
            "+media-insert",
            "--doc",
            args.doc,
            "--file",
            file_path,
            "--selection-with-ellipsis",
            item["selection"],
            "--width",
            width,
            "--align",
            "center",
            "--caption",
            item["alt"],
            "--format",
            "json",
        ]
        print(f"UPLOAD {item['page']}: {file_path}")
        result = subprocess.run(command, text=True, capture_output=True)
        if result.stdout:
            print(result.stdout, end="")
        if result.stderr:
            print(result.stderr, end="", file=sys.stderr)
        if result.returncode != 0:
            raise SystemExit(result.returncode)

        completed.add(reference_key)
        save_completed(args.state, completed)

    print(f"PASS: uploaded {len(completed)} media references in this batch state")


if __name__ == "__main__":
    main()
