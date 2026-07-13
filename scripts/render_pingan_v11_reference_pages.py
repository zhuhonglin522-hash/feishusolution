#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
from typing import Callable, Iterable

from PIL import Image, ImageDraw, ImageFont


WIDTH = 1440
HEIGHT = 810
ROOT = Path("deliverables/china-pingan-first-pitch-outline/assets/reference")
FONT_PATH = Path("/System/Library/Fonts/STHeiti Light.ttc")

BG = "#081226"
PANEL = "#111E37"
PANEL_2 = "#172746"
TEXT = "#F7F9FF"
MUTED = "#AAB6CC"
BLUE = "#3370FF"
CYAN = "#37D6C4"
ORANGE = "#FFB34D"
RED = "#F05757"
GREEN = "#45D19A"
LINE = "#2A3B5C"


def font(size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONT_PATH), size=size)


def canvas(title: str, kicker: str) -> tuple[Image.Image, ImageDraw.ImageDraw]:
    image = Image.new("RGB", (WIDTH, HEIGHT), BG)
    draw = ImageDraw.Draw(image)
    draw.text((64, 44), kicker, fill=BLUE, font=font(24))
    draw.text((64, 82), title, fill=TEXT, font=font(42))
    draw.line((64, 146, 1376, 146), fill=LINE, width=2)
    pill(draw, (1190, 48, 1376, 92), "模拟演示", RED, TEXT, 20)
    return image, draw


def rounded(
    draw: ImageDraw.ImageDraw,
    box: tuple[int, int, int, int],
    fill: str = PANEL,
    outline: str = LINE,
    width: int = 2,
    radius: int = 22,
) -> None:
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def pill(
    draw: ImageDraw.ImageDraw,
    box: tuple[int, int, int, int],
    text: str,
    fill: str,
    text_fill: str = TEXT,
    size: int = 18,
) -> None:
    draw.rounded_rectangle(box, radius=(box[3] - box[1]) // 2, fill=fill)
    bbox = draw.textbbox((0, 0), text, font=font(size))
    x = box[0] + (box[2] - box[0] - (bbox[2] - bbox[0])) / 2
    y = box[1] + (box[3] - box[1] - (bbox[3] - bbox[1])) / 2 - 2
    draw.text((x, y), text, fill=text_fill, font=font(size))


def wrap(text: str, limit: int) -> list[str]:
    lines: list[str] = []
    current = ""
    for char in text:
        if char == "\n":
            lines.append(current)
            current = ""
            continue
        current += char
        if len(current) >= limit:
            lines.append(current)
            current = ""
    if current:
        lines.append(current)
    return lines


def paragraph(
    draw: ImageDraw.ImageDraw,
    xy: tuple[int, int],
    text: str,
    size: int = 22,
    fill: str = MUTED,
    limit: int = 20,
    spacing: int = 10,
) -> int:
    x, y = xy
    lines = wrap(text, limit)
    draw.multiline_text((x, y), "\n".join(lines), fill=fill, font=font(size), spacing=spacing)
    return y + len(lines) * (size + spacing)


def footer(draw: ImageDraw.ImageDraw, text: str) -> None:
    draw.line((64, 754, 1376, 754), fill=LINE, width=1)
    draw.text((64, 770), text, fill=MUTED, font=font(18))


def arrow(draw: ImageDraw.ImageDraw, start: tuple[int, int], end: tuple[int, int]) -> None:
    draw.line((*start, *end), fill=BLUE, width=5)
    x, y = end
    draw.polygon([(x, y), (x - 14, y - 9), (x - 14, y + 9)], fill=BLUE)


def save(image: Image.Image, name: str) -> None:
    ROOT.mkdir(parents=True, exist_ok=True)
    image.save(ROOT / name, format="PNG", optimize=True)


def render_p07() -> None:
    image, draw = canvas("健康养老重点项目：本月三类可解释偏差", "DEMO ①｜集团经营管理分身")
    rounded(draw, (64, 170, 1376, 242), PANEL_2, BLUE)
    draw.text((90, 190), "问题：本月有哪些偏差？最需要集团推动的三件事是什么？", fill=TEXT, font=font(27))
    cards = [
        ("里程碑延迟", "养老服务网络联调较原计划晚 6 天", "项目周报 · 07/10", ORANGE),
        ("依赖未解除", "两条线仍待确认统一的服务口径", "跨部门会议纪要 · 07/09", RED),
        ("关键决策待确认", "试运行城市范围需在周五前确定", "项目决策记录 · 07/11", CYAN),
    ]
    for idx, (headline, detail, source, color) in enumerate(cards):
        x = 64 + idx * 438
        rounded(draw, (x, 274, x + 408, 480), PANEL, color)
        pill(draw, (x + 22, 294, x + 144, 332), f"偏差 {idx + 1}", color, BG, 18)
        draw.text((x + 22, 354), headline, fill=TEXT, font=font(28))
        paragraph(draw, (x + 22, 400), detail, 21, MUTED, 16, 7)
        draw.text((x + 22, 449), source, fill=color, font=font(17))
    rounded(draw, (64, 516, 1376, 728), PANEL_2, LINE)
    draw.text((90, 540), "从事实到行动", fill=TEXT, font=font(27))
    actions = ["展开引用依据", "区分事实 / 待核验判断", "确认责任人和截止时间", "生成行动单并回到任务"]
    for idx, action in enumerate(actions):
        x = 92 + idx * 316
        pill(draw, (x, 602, x + 260, 654), action, BLUE if idx < 3 else GREEN, TEXT, 18)
        if idx < 3:
            arrow(draw, (x + 266, 628), (x + 302, 628))
    footer(draw, "所有名称与数据均为模拟；不展示无来源综合分、财务影响估算或经营预测。")
    save(image, "p07-management-clone.png")


def render_p08() -> None:
    image, draw = canvas("一次会议，如何自然变成可追踪的项目行动", "具体产品体验｜飞书真实工作表面")
    steps = [
        ("飞书会议", "决策与分歧\n自动进入纪要", BLUE),
        ("飞书文档", "引用原话与材料\n形成统一版本", CYAN),
        ("项目 / 多维表格", "变更同步到里程碑\n依赖与风险可见", ORANGE),
        ("飞书任务", "责任人、截止时间\n回到行动闭环", GREEN),
    ]
    for idx, (name, detail, color) in enumerate(steps):
        x = 64 + idx * 332
        rounded(draw, (x, 230, x + 286, 550), PANEL, color)
        pill(draw, (x + 24, 254, x + 144, 296), f"0{idx + 1}", color, BG, 19)
        draw.text((x + 24, 336), name, fill=TEXT, font=font(29))
        paragraph(draw, (x + 24, 390), detail, 22, MUTED, 13, 9)
        if idx < 3:
            arrow(draw, (x + 292, 392), (x + 326, 392))
    rounded(draw, (64, 590, 1376, 720), PANEL_2, LINE)
    draw.text((92, 615), "AI 在同一权限与工作上下文中整理信息；专业判断仍由项目负责人和授权角色完成。", fill=TEXT, font=font(25))
    draw.text((92, 668), "本页只证明产品表面和协同路径，不证明已经连接平安真实系统。", fill=MUTED, font=font(21))
    footer(draw, "所有项目、产品、会议与任务内容均为模拟。")
    save(image, "p08-insurance-ai-pm.png")


def render_p10() -> None:
    image, draw = canvas("不用 Logo 墙，用两个可核验的客户案例卡", "客户验证｜发布前逐项过授权门禁")
    cases = [
        ("金融机构", "复杂度", "多角色、多权限、强审计", "使用场景", "知识协同与流程闭环", BLUE),
        ("大型集团", "复杂度", "多业务、多地域、跨部门", "使用场景", "项目协同与经营行动", CYAN),
    ]
    for idx, (name, k1, v1, k2, v2, color) in enumerate(cases):
        x = 64 + idx * 656
        rounded(draw, (x, 206, x + 624, 654), PANEL, color)
        pill(draw, (x + 32, 234, x + 188, 278), name, color, BG, 20)
        draw.text((x + 32, 322), "客户名称 / Logo", fill=TEXT, font=font(30))
        draw.text((x + 32, 366), "仅在获得对客授权后显示", fill=RED, font=font(20))
        draw.text((x + 32, 430), k1, fill=MUTED, font=font(19))
        draw.text((x + 150, 430), v1, fill=TEXT, font=font(23))
        draw.text((x + 32, 492), k2, fill=MUTED, font=font(19))
        draw.text((x + 150, 492), v2, fill=TEXT, font=font(23))
        draw.line((x + 32, 548, x + 592, 548), fill=LINE, width=1)
        draw.text((x + 32, 574), "公开结果 / 引语：有原始证据才展示", fill=color, font=font(20))
    footer(draw, "未通过授权或证据门禁时，使用匿名类型卡；不制造客户结果数字。")
    save(image, "p10-customer-cases.png")


def render_p12() -> None:
    image, draw = canvas("AI 使用什么身份、调用什么数据，必须说得清", "安全与权限｜三类边界分别设计")
    lanes = [
        ("用户身份", "代表谁？\n继承哪些个人权限？", BLUE),
        ("应用 / 服务身份", "被授予什么能力？\n后台任务如何受控？", ORANGE),
        ("业务数据域", "允许哪些字段？\n目的、期限与地域？", CYAN),
    ]
    for idx, (title, detail, color) in enumerate(lanes):
        x = 64 + idx * 438
        rounded(draw, (x, 205, x + 408, 445), PANEL, color)
        pill(draw, (x + 24, 228, x + 180, 272), title, color, BG, 19)
        paragraph(draw, (x + 24, 316), detail, 23, TEXT, 16, 10)
    rounded(draw, (64, 486, 1376, 718), PANEL_2, LINE)
    draw.text((90, 512), "每次调用都要回答", fill=TEXT, font=font(27))
    questions = ["授权来源", "最小必要字段", "引用与拦截", "调用日志", "审计责任", "撤销机制", "人工决定"]
    for idx, item in enumerate(questions):
        x = 90 + (idx % 4) * 310
        y = 576 + (idx // 4) * 62
        pill(draw, (x, y, x + 252, y + 44), item, BLUE if idx < 4 else LINE, TEXT, 18)
    footer(draw, "不承诺所有 AI 场景天然沿用用户权限；部署、模型、网络与数据流向需联合确认。")
    save(image, "p12-ai-permission-security.png")


def render_p19() -> None:
    image, draw = canvas("外围协同、核心不动：四级渐进接入", "科技对话｜先证明价值，再逐层增加权限")
    levels = [
        ("L0", "完全模拟", "不接真实数据", "#213354"),
        ("L1", "身份 + 通知 + 深链", "通知正文不带敏感内容", "#244778"),
        ("L2", "最小事件与状态", "字段、期限、日志可审计", "#215E71"),
        ("L3", "经审批上下文与受控行动", "专业决定由授权人员完成", "#176D5E"),
    ]
    for idx, (level, title, detail, color) in enumerate(levels):
        x = 64 + idx * 328
        y = 214 - idx * 10
        rounded(draw, (x, y, x + 290, 438), color, LINE)
        pill(draw, (x + 22, y + 22, x + 92, y + 62), level, BLUE if idx < 3 else GREEN, TEXT, 19)
        draw.text((x + 22, y + 92), title, fill=TEXT, font=font(25))
        paragraph(draw, (x + 22, y + 142), detail, 19, MUTED, 13, 8)
        if idx < 3:
            arrow(draw, (x + 296, y + 116), (x + 320, y + 116))
    rounded(draw, (64, 484, 1376, 718), PANEL_2, LINE)
    draw.text((90, 510), "必须共同回答的开放问题", fill=TEXT, font=font(26))
    items = ["身份如何映射", "允许哪些数据域与字段", "部署 / 模型 / 网络边界", "日志、审计与撤销由谁负责"]
    for idx, item in enumerate(items):
        x = 90 + idx * 315
        rounded(draw, (x, 568, x + 276, 662), PANEL, BLUE)
        paragraph(draw, (x + 18, 590), item, 20, TEXT, 12, 6)
    footer(draw, "四级路径不是实施承诺；每一级都需平安业务、科技、安全与合规共同确认。")
    save(image, "p19-progressive-access.png")


def render_p22() -> None:
    image, draw = canvas("一项假设变更，如何影响评审与跨部门行动", "DEMO ②｜保险新品 AI 项目经理")
    columns = [
        ("统一版本", "精算假设 V3\n07/11 更新", "引用：产品评审文档", BLUE),
        ("影响识别", "2 项依赖受影响\n1 项待决策", "引用：会议纪要 / 任务", ORANGE),
        ("评审包与行动", "补充材料 3 项\n责任人 4 位", "生成评审包并进入任务", GREEN),
    ]
    for idx, (title, detail, source, color) in enumerate(columns):
        x = 64 + idx * 438
        rounded(draw, (x, 210, x + 408, 566), PANEL, color)
        pill(draw, (x + 24, 234, x + 162, 276), f"0{idx + 1} {title}", color, BG, 18)
        paragraph(draw, (x + 24, 332), detail, 28, TEXT, 13, 13)
        draw.line((x + 24, 468, x + 384, 468), fill=LINE, width=1)
        paragraph(draw, (x + 24, 494), source, 19, color, 18, 7)
        if idx < 2:
            arrow(draw, (x + 414, 388), (x + 430, 388))
    rounded(draw, (64, 602, 1376, 718), PANEL_2, LINE)
    draw.text((90, 628), "固定三步：打开变更 → 展开影响和引用 → 生成评审包与行动清单", fill=TEXT, font=font(24))
    draw.text((90, 674), "不自由输入，不切换项目，不替代项目负责人或专业与合规决定。", fill=MUTED, font=font(20))
    footer(draw, "所有项目、名称、数字与材料均为模拟，不代表平安真实产品研发状态。")
    save(image, "p22-product-innovation-demo.png")


def render_p24() -> None:
    image, draw = canvas("复杂医疗险理赔：下一步先核验什么？", "DEMO ③｜复杂理赔联合研判")
    rounded(draw, (64, 182, 384, 694), PANEL, BLUE)
    pill(draw, (88, 208, 224, 250), "虚构案件", BLUE, TEXT, 18)
    draw.text((88, 288), "案件事实", fill=TEXT, font=font(27))
    facts = ["涉及等待期", "存在既往就诊记录", "材料来自多家医院", "尚未形成赔付结论"]
    for idx, item in enumerate(facts):
        y = 350 + idx * 66
        draw.ellipse((90, y + 6, 104, y + 20), fill=CYAN)
        draw.text((120, y), item, fill=MUTED, font=font(20))
    rounded(draw, (416, 182, 920, 694), PANEL, ORANGE)
    pill(draw, (442, 208, 590, 250), "问题树", ORANGE, BG, 18)
    branches = [
        ("保障责任", "适用条款与除外责任"),
        ("时间线", "等待期与就诊时间"),
        ("材料一致性", "诊断、票据与病历"),
        ("异常信号", "需进一步补证的事实"),
    ]
    for idx, (title, detail) in enumerate(branches):
        y = 292 + idx * 88
        draw.text((446, y), title, fill=TEXT, font=font(22))
        draw.text((620, y), detail, fill=MUTED, font=font(19))
        draw.line((446, y + 42, 890, y + 42), fill=LINE, width=1)
    rounded(draw, (952, 182, 1376, 694), PANEL, GREEN)
    pill(draw, (978, 208, 1154, 250), "依据与协同", GREEN, BG, 18)
    paragraph(draw, (978, 292), "展开适用条款\n引用历史相似案例\n生成待补证据\n标记协同部门\n提出升级建议", 22, TEXT, 16, 16)
    rounded(draw, (978, 580, 1350, 658), "#3A1F2A", RED)
    draw.text((1000, 602), "不输出赔付或拒付结论", fill=TEXT, font=font(22))
    footer(draw, "所有案件、材料、条款引用与协同信息均为模拟；最终决定由授权理赔人员作出。")
    save(image, "p24-underwriting-judgement.png")


def main(renderers: Iterable[Callable[[], None]] | None = None) -> None:
    selected = renderers or (
        render_p07,
        render_p08,
        render_p10,
        render_p12,
        render_p19,
        render_p22,
        render_p24,
    )
    for renderer in selected:
        renderer()
    print("PASS: rendered 7 V11.1 reference pages")


if __name__ == "__main__":
    main()
