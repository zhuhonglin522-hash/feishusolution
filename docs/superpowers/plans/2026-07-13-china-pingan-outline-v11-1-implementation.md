# 中国平安首次高层汇报大纲 V11.1 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 按双视角评审的 Must/Should 定向修订中国平安首次高层汇报大纲，并同步本地稿、飞书文档和现有 PR。

**Architecture:** 保留 28+2 页与四章文件边界，在现有 Markdown 中做定向内容重写；用确定性参考图替换高风险视觉；扩展现有 Python 校验器检查时间、Demo、权限与 CTA 边界；沿用现有飞书发布脚本完成整篇重建和图片回插。

**Tech Stack:** Markdown、Python 3、Pillow、lark-cli、Git/GitHub。

---

### Task 1: 重写会议结构与开场

**Files:**
- Modify: `deliverables/china-pingan-first-pitch-outline/00-executive.md`
- Modify: `deliverables/china-pingan-first-pitch-outline/README.md`
- Modify: `deliverables/china-pingan-first-pitch-outline/01-feishu-intro-p01-p13.md`

- [ ] **Step 1:** 将会议时间改为 34–35 分钟主讲、10–11 分钟讨论。
- [ ] **Step 2:** 在 P1/P2 前三分钟加入平安业务 AI 领先认知，P14 保留完整证据链。
- [ ] **Step 3:** 压缩 P4–P6，将 P9 标记为可跳过页。
- [ ] **Step 4:** 把 P8 改为具体产品体验，不再称为 Demo②。
- [ ] **Step 5:** 将 P10 改为两个带公开证据边界的案例卡，将 P12 改为三类身份与治理边界。

### Task 2: 重写平安命题与接入边界

**Files:**
- Modify: `deliverables/china-pingan-first-pitch-outline/02-pingan-command-p14-p19.md`

- [ ] **Step 1:** 给 P14 增加年份、口径、原始来源与发布门禁。
- [ ] **Step 2:** 将 P15 固定为 30–40 秒确定性走查，不计为第四个正式 Demo。
- [ ] **Step 3:** 压缩 P16–P17，P18 增加与门户/BPM/业务 APP/Agent 平台的差异说明。
- [ ] **Step 4:** 按 L0 模拟、L1 身份通知深链、L2 最小事件状态、L3 经审批上下文与行动重写 P19，并补四个开放架构问题。

### Task 3: 重写价值闭环、Demo②③和指标

**Files:**
- Modify: `deliverables/china-pingan-first-pitch-outline/03-value-loops-p20-p25.md`

- [ ] **Step 1:** 将 P20 的四类接缝映射到三个业务闭环。
- [ ] **Step 2:** 在 P22 承载正式 Demo②，只演示保险新品统一版本、依赖、风险、评审包和行动。
- [ ] **Step 3:** 将 P24 固定为复杂医疗险理赔联合研判，不混用核保、定价和自动赔付结论。
- [ ] **Step 4:** 将 P25 收敛为每个场景 2–3 个首期指标，并注明数据来源和口径 Owner。

### Task 4: 降低下一步承诺并更新验收清单

**Files:**
- Modify: `deliverables/china-pingan-first-pitch-outline/04-next-step-p26-p28.md`
- Modify: `deliverables/china-pingan-first-pitch-outline/05-appendix-b01-b02.md`

- [ ] **Step 1:** 将 P27 改为指定窗口、确认 90 分钟诊断安排、5 个工作日内确认参会人与时间。
- [ ] **Step 2:** 将首个交付物改为一页《场景诊断结论》，验证章程仅在双方决定继续时形成。
- [ ] **Step 3:** 更新内容、图片、安全、Demo 与时间验收清单。

### Task 5: 更新参考图与素材映射

**Files:**
- Create: `scripts/render_pingan_v11_reference_pages.py`
- Modify: `deliverables/china-pingan-first-pitch-outline/assets/reference/p07-management-clone.png`
- Modify: `deliverables/china-pingan-first-pitch-outline/assets/reference/p08-insurance-ai-pm.png`
- Create: `deliverables/china-pingan-first-pitch-outline/assets/reference/p10-customer-cases.png`
- Modify: `deliverables/china-pingan-first-pitch-outline/assets/reference/p12-ai-permission-security.png`
- Create: `deliverables/china-pingan-first-pitch-outline/assets/reference/p19-progressive-access.png`
- Create: `deliverables/china-pingan-first-pitch-outline/assets/reference/p22-product-innovation-demo.png`
- Modify: `deliverables/china-pingan-first-pitch-outline/assets/reference/p24-underwriting-judgement.png`
- Modify: `deliverables/china-pingan-first-pitch-outline/material-manifest.tsv`

- [ ] **Step 1:** 用 Pillow 按 16:9、飞书蓝和信息卡片样式生成七张确定性参考图。
- [ ] **Step 2:** 把图片中的数字、名称和案件明确标为模拟，不绘制真实平安客户或内部数据。
- [ ] **Step 3:** 更新 Markdown 图片引用和素材 Manifest，保持复用/微调/新作判断真实。

### Task 6: 扩展自动校验并运行检查

**Files:**
- Modify: `scripts/validate_pingan_outline.py`

- [ ] **Step 1:** 增加 35/10 时间、三个正式 Demo、P12 身份边界、P19 Level 顺序与 P27 CTA 检查。
- [ ] **Step 2:** 运行 `python3 scripts/render_pingan_v11_reference_pages.py`，预期生成七张 PNG。
- [ ] **Step 3:** 运行 `python3 scripts/validate_pingan_outline.py`，预期输出 `PASS`。
- [ ] **Step 4:** 运行 `rg -n "41\\.5|3\\.5 分钟高层追问|一页《联合验证章程》|只能看到“这个人" deliverables/china-pingan-first-pitch-outline`，预期主汇报中无旧口径残留。

### Task 7: 更新飞书文档并核验

**Files:**
- Modify: `scripts/prepare_pingan_lark_publish.py`

- [ ] **Step 1:** 运行 `python3 scripts/prepare_pingan_lark_publish.py` 生成可上传 Markdown 与图片清单。
- [ ] **Step 2:** 用 `lark-cli docs +update --command overwrite --doc-format markdown` 更新原文档正文。
- [ ] **Step 3:** 用 `python3 scripts/upload_pingan_lark_media.py --doc ETWddvLVponEHwxJkwWc5ikjnxg` 回插全部本地图片。
- [ ] **Step 4:** 用 `lark-cli docs +fetch --scope outline --max-depth 3 --detail with-ids` 核验 28+2 页标题；再抽查 P1、P12、P19、P22、P24、P27。

### Task 8: 提交并更新 Pull Request

**Files:**
- Add all intentional V11.1 files above.

- [ ] **Step 1:** 运行 `git diff --check`，预期无空白错误。
- [ ] **Step 2:** 提交 V11.1 本地修改。
- [ ] **Step 3:** 将变更同步到 `codex/pingan-outline-doc-pr` 并推送。
- [ ] **Step 4:** 确认 Pull Request #1 仍为 open、draft 且 mergeable。

