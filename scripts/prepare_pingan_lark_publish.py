#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re


ROOT = Path("deliverables/china-pingan-first-pitch-outline").resolve()
CANONICAL_ROOT = Path(
    "/Users/bytedance/Documents/中国平安/deliverables/"
    "china-pingan-first-pitch-outline"
)
CHUNKS = (
    "00-executive.md",
    "01-feishu-intro-p01-p13.md",
    "02-pingan-command-p14-p19.md",
    "03-value-loops-p20-p25.md",
    "04-next-step-p26-p28.md",
    "05-appendix-b01-b02.md",
)
PAGE_HEADING = re.compile(r"^### ((?:P\d+)|(?:B\d+))｜(.+)$")
IMAGE = re.compile(r"^!\[([^]]*)\]\(([^)]+)\)\s*$")


def local_asset_path(image_path: str) -> Path:
    candidate = Path(image_path)
    if not candidate.is_absolute():
        return (ROOT / candidate).resolve()
    try:
        relative_path = candidate.relative_to(CANONICAL_ROOT)
    except ValueError as error:
        raise ValueError(f"unsupported absolute image path: {image_path}") from error
    return ROOT / relative_path


def prepare(output_dir: Path) -> list[dict[str, str]]:
    output_dir.mkdir(parents=True, exist_ok=True)
    images: list[dict[str, str]] = []
    document_chunks: list[str] = []

    for chunk_name in CHUNKS:
        source = ROOT / chunk_name
        output_lines: list[str] = []
        page_id = ""
        page_title = ""

        for line in source.read_text(encoding="utf-8").splitlines():
            heading_match = PAGE_HEADING.match(line)
            if heading_match:
                page_id = heading_match.group(1)
                page_title = f"{page_id}｜{heading_match.group(2)}"

            image_match = IMAGE.match(line)
            if not image_match:
                output_lines.append(line)
                continue

            if not page_id:
                raise ValueError(f"image before page heading in {chunk_name}: {line}")
            local_path = local_asset_path(image_match.group(2))
            if not local_path.is_file():
                raise FileNotFoundError(local_path)
            images.append(
                {
                    "page": page_id,
                    "selection": page_title,
                    "alt": image_match.group(1),
                    "file": str(local_path.relative_to(Path.cwd())),
                    "chunk": chunk_name,
                }
            )

        output_path = output_dir / chunk_name
        chunk_text = "\n".join(output_lines) + "\n"
        output_path.write_text(chunk_text, encoding="utf-8")
        document_chunks.append(chunk_text.rstrip())

    (output_dir / "document.md").write_text(
        "\n\n".join(document_chunks) + "\n",
        encoding="utf-8",
    )

    manifest_path = output_dir / "images.json"
    manifest_path.write_text(
        json.dumps(images, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return images


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(".lark-publish"),
    )
    args = parser.parse_args()
    images = prepare(args.output_dir)
    if len(images) != 26:
        raise SystemExit(f"expected 26 image references, found {len(images)}")
    print(f"PASS: prepared {len(CHUNKS)} chunks and {len(images)} image references")


if __name__ == "__main__":
    main()
