#!/usr/bin/env python3
from pathlib import Path
import re
import sys

ROOT = Path("deliverables/china-pingan-first-pitch-outline").resolve()
CANONICAL_ROOT = Path(
    "/Users/bytedance/Documents/中国平安/deliverables/"
    "china-pingan-first-pitch-outline"
)
CHUNKS = [
    ROOT / "00-executive.md",
    ROOT / "01-feishu-intro-p01-p13.md",
    ROOT / "02-pingan-command-p14-p19.md",
    ROOT / "03-value-loops-p20-p25.md",
    ROOT / "04-next-step-p26-p28.md",
    ROOT / "05-appendix-b01-b02.md",
]
EXPECTED = [f"P{i}" for i in range(1, 29)] + ["B1", "B2"]
MATERIAL_PAGES = {
    "P2", "P3", "P4", "P5", "P6", "P9", "P10", "P11",
    "P16", "P18", "P19", "P20", "P21", "P22", "P25",
}
FIELDS = (
    "**时间：**",
    "**制作方式：**",
    "**核心价值：**",
    "**内容清单：**",
    "**讲述与转场：**",
    "**视觉参考：**",
)
GLOBAL_PHRASES = ("从业务 AI 领先，到组织 AI 协同领先",)
PAGE_PHRASES = {
    "P15": (
        "个体样本，不代表全体使用口径",
        "飞书不能成为第 12 个 APP",
        "只汇聚经授权的事件、待办、知识和协同状态",
        "去原系统办理",
    ),
    "P27": (
        "90 分钟联合场景诊断",
        "会后 5 个工作日内",
        "一页《联合验证章程》",
        "不是立项会，也不是采购会",
    ),
}

errors: list[str] = []
for chunk in CHUNKS:
    if not chunk.is_file():
        errors.append(f"missing chunk: {chunk}")

if errors:
    print("\n".join(errors), file=sys.stderr)
    raise SystemExit(1)

text = "\n\n".join(chunk.read_text(encoding="utf-8") for chunk in CHUNKS)
matches = list(re.finditer(r"^### ((?:P\d+)|(?:B\d+))｜", text, re.MULTILINE))
page_ids = [match.group(1) for match in matches]
if page_ids != EXPECTED:
    errors.append(f"page order mismatch: {page_ids}")

sections: dict[str, str] = {}
for index, match in enumerate(matches):
    page_id = match.group(1)
    end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
    section = text[match.start():end]
    sections[page_id] = section
    for field in FIELDS:
        if field not in section:
            errors.append(f"{page_id} missing field {field}")
    if page_id in MATERIAL_PAGES and "![" not in section:
        errors.append(f"{page_id} missing material screenshot")

for phrase in GLOBAL_PHRASES:
    if phrase not in text:
        errors.append(f"missing global phrase: {phrase}")

for page_id, phrases in PAGE_PHRASES.items():
    section = sections.get(page_id, "")
    for phrase in phrases:
        count = section.count(phrase)
        if count != 1:
            errors.append(f"{page_id} phrase count {count}: {phrase}")

for chunk in CHUNKS:
    chunk_text = chunk.read_text(encoding="utf-8")
    for image_path in re.findall(r"!\[[^\]]*\]\(([^)]+)\)", chunk_text):
        if image_path.startswith(("http://", "https://")):
            continue
        candidate = Path(image_path)
        if not candidate.is_absolute():
            candidate = (chunk.parent / candidate).resolve()
        elif not candidate.is_file():
            try:
                relative_path = candidate.relative_to(CANONICAL_ROOT)
            except ValueError:
                pass
            else:
                candidate = ROOT / relative_path
        if not candidate.is_file():
            errors.append(f"missing image from {chunk.name}: {image_path}")

if errors:
    print("FAIL", file=sys.stderr)
    print("\n".join(f"- {error}" for error in errors), file=sys.stderr)
    raise SystemExit(1)

print("PASS: 28 main pages, 2 backup pages, required fields, images, and First Pitch boundaries")
