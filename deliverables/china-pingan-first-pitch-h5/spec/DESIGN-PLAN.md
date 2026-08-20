# 中国平安 × 飞书首次高层汇报 V11.1 · DESIGN PLAN

stance: raw-first

## 场景与锁定约束

- 受众：中国平安集团高管与科技/数字化负责人。
- 决策：建立组织 AI 协同认知；确认一位窗口及是否安排 90 分钟联合场景诊断。
- 时间：34 分钟主讲 + 11 分钟讨论。
- 页数与顺序：严格 P1–P28、B1–B2，共 30 页。
- 正式 Demo：仅 P7、P22、P24；P8 是产品体验，P15 是确定性走查。
- 机制页：P7/P8/P15/P22/P24 使用 `schema:iframe-embed`；其余页面（含 P1/P28）使用 raw。
- 证据门禁：P5/P9/P10/P14 未通过时按页内降级策略处理，不把旧截图或未授权客户当作当前事实。
- 云端资产：本轮不需要补查；以锁定 source dossier、24 张本地图片和官方 framework/product assets 为准。

## 叙事弧

平安业务 AI 已经领先 → 飞书为什么有资格讨论组织协同 → 产品、客户、安全是否可信 → 业务 AI 不自然等于组织智能 → 飞书作为既有体系之上的组织 AI 协同层 → 三个业务闭环 → 只确认一次场景诊断。

## 全局视觉方向

- 画布 1440×810，深色飞书母版；飞书蓝/青/紫负责结构，平安红只作风险、边界和共品牌点缀。
- raw 正文优先使用证据链、边界带、四角框架、分层架构、渐进管线、飞轮和 CTA，不做“全 deck 三卡片”。
- 正文 20–24px 起，模块标题 28–32px，页标题 48px，hero 48–56px；证据数字可到 72px。
- 所有客户、数字、认证与专业判断均显示来源/口径/模拟或授权边界。
- 不生成图片、不仿制客户 Logo、不使用 emoji 或泛科技机器人插画。

## Design pass

| 页 | key | Q0 角色 | Q1 唯一重点 | path / pattern | 时长 |
|---|---|---|---|---|---:|
| P1 | `business-ai-to-org-capability` | 结论页 | 平安已经让业务 AI 领先，下一步是让这些能力跨组织形成复利。 | `raw:ceremonial-hero` · ceremonial hero | 0.5 |
| P2 | `no-new-system-replacement` | 对比页 | 已有强系统与强 AI 继续负责专业深度，飞书只讨论组织协同增量。 | `raw:boundary-bridge` · D Boundary band + bridge | 0.5 |
| P3 | `born-from-complex-org` | 证据页 | 飞书首先是一套从复杂组织真实实践中长出来的工作方式。 | `raw:iron-four-corners` · H Iron 4-corners | 0.5 |
| P4 | `unified-work-entry` | 方法论页 | 同一身份、权限和上下文，让沟通、知识、业务与 AI 在同一工作现场汇合。 | `raw:hub-spoke-work-platform` · hub-and-spoke product constellation | 0.6 |
| P5 | `ai-in-every-work-layer` | 证据页 | 飞书 AI 覆盖创作、知识、数据、流程与开发，但本页只在通过当前性门禁后使用。 | `raw:portfolio-bands` · layered capability bands | 0.4 |
| P6 | `org-context-action-loop` | 结论页 | 决定企业 AI 是否可用的，不只是模型，而是角色、权限、知识、流程与协作关系。 | `raw:threshold-bridge` · two-side threshold bridge | 0.5 |
| P7 | `management-deviation-demo` | 证据页（正式 Demo） | 把重点项目偏差从“答案”推进到引用、责任人与行动。 | `schema:iframe-embed` · desktop iframe evidence-to-action | 2.5 |
| P8 | `meeting-to-task-experience` | 方法论页（产品体验） | 一场会议中的决定自然进入文档、项目看板与有责任人的任务。 | `schema:iframe-embed` · desktop iframe meeting-to-task | 1.2 |
| P9 | `enterprise-scale-proof` | 证据页 | 飞书具备持续服务大型企业的投入能力；如果证据门禁不过，本页整页跳过。 | `raw:gated-proof-timeline` · evidence timeline with gate | 0.2 |
| P10 | `financial-enterprise-evidence` | 证据页 | 两个可防守的复杂组织案例，比 Logo 墙更能证明金融与集团服务能力。 | `raw:two-evidence-cases` · paired evidence cases | 0.8 |
| P11 | `security-lifecycle` | 方法论页 | 安全从身份到合规贯穿数据全生命周期，而不是销售附页。 | `raw:lifecycle-security-rail` · 7-stage lifecycle rail + proof strip | 0.7 |
| P12 | `ai-identity-data-boundary` | 方法论页 | 用户身份、应用/服务身份与业务数据域必须分别授权、留痕和撤销。 | `raw:three-identity-governance` · three-domain governance matrix | 1 |
| P13 | `new-org-work-model` | 结论页 | 飞书让人、知识、业务系统、AI 与行动闭环在同一工作现场汇合。 | `raw:five-node-convergence` · five-node convergence | 0.3 |
| P14 | `pingan-production-ai-proof` | 证据页 | 平安已形成员工采用—Agent 建设—模型调用—生产结果的规模化 AI 证据链。 | `raw:four-beat-evidence-chain` · four-beat evidence chain | 1.1 |
| P15 | `not-the-twelfth-app` | 对比页（确定性走查） | 专业 APP 继续办理交易，飞书只汇聚经授权的事件、待办、知识与协同状态。 | `schema:iframe-embed` · desktop iframe authorized-workbench | 1 |
| P16 | `business-ai-not-org-intelligence` | 对比页 | 模型、Agent 和系统规模化，不会自动生成共同上下文、责任行动与授权复盘。 | `raw:not-equal-bridge` · D Boundary band + not-equal bridge | 0.8 |
| P17 | `four-org-seams` | 现象呈现页 | 跨组织事项天然没有单一系统负责到底，四类接缝值得共同验证。 | `raw:iron-four-seams` · H Iron 4-corners | 1.3 |
| P18 | `org-ai-collaboration-layer` | 方法论页 | 飞书不替门户、BPM、业务 APP 或 Agent 平台，而把授权上下文、人、行动与复盘组织在同一工作现场。 | `raw:layered-architecture-comparison` · layered architecture + comparison rail | 2 |
| P19 | `progressive-access-levels` | 方法论页 | 先模拟与通知深链，再到最小事件状态，最后才讨论经审批上下文与受控行动。 | `raw:four-level-access-pipeline` · I 4-level progressive pipeline + open-question rail | 1.8 |
| P20 | `three-value-loops` | 方法论页 | 经营决策、产品创新、专业判断共用同一套上下文—AI—人—行动—资产机制。 | `raw:three-plus-one-loop-map` · A 3+1 hero pattern | 1 |
| P21 | `management-responsibility-loop` | 方法论页 | 经营界面的价值不止查到答案，而是把异常推进为责任、行动与复盘。 | `raw:flywheel-with-kpi-strip` · four-stage flywheel + KPI strip | 1.7 |
| P22 | `insurance-product-demo` | 证据页（正式 Demo） | 一项假设变更如何影响依赖、评审材料与跨部门责任行动。 | `schema:iframe-embed` · desktop iframe change-impact-to-action | 3.2 |
| P23 | `expert-judgement-path` | 方法论页 | 复杂理赔需要沉淀可解释、可引用、可校正的联合研判路径，而不是通用答案库。 | `raw:four-stage-judgement-pipeline` · I 4-step judgement pipeline | 1.1 |
| P24 | `medical-claims-demo` | 证据页（正式 Demo） | AI 组织事实、问题树、引用与补证协同，最终决定仍由授权理赔人员作出。 | `schema:iframe-embed` · desktop iframe question-tree-and-evidence | 3 |
| P25 | `value-measurement-chain` | 方法论页 | 短周期先测可归因的组织行为变化，再观察运营结果与长期贡献。 | `raw:three-layer-value-ladder` · three-layer causal ladder | 2 |
| P26 | `scenario-selection-principles` | 方法论页 | 用高层相关、跨越接缝、低侵入、可度量四条原则共同筛场景，而不是外部替平安排序。 | `raw:four-principle-filter` · four-principle filter + equal trigger tags | 1 |
| P27 | `diagnostic-next-step` | 结论页 | 首次拜访只请求一个最小承诺：指定窗口，并判断是否值得安排一次 90 分钟诊断。 | `raw:minimum-commitment-cta` · cta-box + four-field action rail | 1.5 |
| P28 | `org-ai-collaboration-close` | 结论页 | 业务 AI 领先之后，让人、知识、流程与智能体跨越组织接缝。 | `raw:ceremonial-close` · ceremonial closing hero | 0.5 |
| B1 | `minimum-validation-scope` | 方法论页 | 只有客户已点名真实项目时，才把现场输入转成候选评估与最小验证范围。 | `raw:matrix-plus-scope` · decision matrix + minimum-scope hero | 按需 |
| B2 | `eight-week-reference-framework` | 方法论页 | 8 周只是双方形成场景共识后的参考框架，且必须同时定义继续、校正与停止。 | `raw:timeline-with-exit-verdicts` · I 5-step timeline + B verdict cards | 按需 |

## 逐页设计规格

### P1 · business-ai-to-org-capability

- Q0：结论页
- Q1：平安已经让业务 AI 领先，下一步是让这些能力跨组织形成复利。
- Q2 A：唯一主张/主结构｜字号 48–56px（证据数字可 72px）｜容器 页面一级 hero｜装饰 ceremonial hero 的主连线/主轴，最多一处克制渐变｜对齐 左或沿主轴｜字距 -0.02em｜字重 800
- Q2 B：2–4 个关键模块｜字号 28–32px｜容器 二级卡/轨道/层级｜装饰 1px 品牌色边框或色条｜对齐 左｜字距 -0.01em｜字重 700
- Q2 C：解释、证据、开放问题｜字号 20–24px｜容器 三级浅色 zone/窄带｜装饰 hairline/小标签｜对齐 左｜字距 normal｜字重 500
- Q2 D：来源、口径、模拟/权限边界｜字号 16–18px｜容器 底部注脚带｜装饰 无或单色提示点｜对齐 左｜字距 0.01em｜字重 500
- Q3：黑白框架先验证 ceremonial hero 的主次、留白与 1/3 眯眼焦点；不以缩字号换容量。
- Q4：深海军蓝底；飞书蓝/青/紫用于结构，平安红仅作风险与共品牌点缀；无 emoji、无伪造 Logo、无真实阴影
- Design intent：P1 是结论页，唯一重点是“平安已经让业务 AI 领先，下一步是让这些能力跨组织形成复利。”；以 ceremonial hero 形成一眼可复述的结构。
- Pattern：ceremonial hero
- Density：1 个主张 + 3 个支撑块 + 1 条边界/来源；超出下沉，不缩字号。
- Content：中国平安 × 飞书组织级 AI 协同交流；不讨论 AI 启蒙，不讨论替换现有系统；根据平安 2025 年公开披露：AI 已进入员工采用、Agent 建设与业务主流程
- Evidence：input/outline/01-feishu-intro-p01-p13.md#P1；P14 统一承接完整数字与来源；P1 不摆数字
- Assets needed：framework:lark-logo.png；framework:lark-cover-bg.jpg；缺口：共享客户 Logo 池未发现中国平安官方 Logo；不得生成仿制标识，交付前补官方资产或使用纯文字共品牌
- Boundary：不把平安描述为等待 AI 启蒙的客户。

### P2 · no-new-system-replacement

- Q0：对比页
- Q1：已有强系统与强 AI 继续负责专业深度，飞书只讨论组织协同增量。
- Q2 A：唯一主张/主结构｜字号 48–56px（证据数字可 72px）｜容器 页面一级 hero｜装饰 D Boundary band + bridge 的主连线/主轴，最多一处克制渐变｜对齐 左或沿主轴｜字距 -0.02em｜字重 800
- Q2 B：2–4 个关键模块｜字号 28–32px｜容器 二级卡/轨道/层级｜装饰 1px 品牌色边框或色条｜对齐 左｜字距 -0.01em｜字重 700
- Q2 C：解释、证据、开放问题｜字号 20–24px｜容器 三级浅色 zone/窄带｜装饰 hairline/小标签｜对齐 左｜字距 normal｜字重 500
- Q2 D：来源、口径、模拟/权限边界｜字号 16–18px｜容器 底部注脚带｜装饰 无或单色提示点｜对齐 左｜字距 0.01em｜字重 500
- Q3：黑白框架先验证 D Boundary band + bridge 的主次、留白与 1/3 眯眼焦点；不以缩字号换容量。
- Q4：深海军蓝底；飞书蓝/青/紫用于结构，平安红仅作风险与共品牌点缀；无 emoji、无伪造 Logo、无真实阴影
- Design intent：P2 是对比页，唯一重点是“已有强系统与强 AI 继续负责专业深度，飞书只讨论组织协同增量。”；以 D Boundary band + bridge 形成一眼可复述的结构。
- Pattern：D Boundary band + bridge
- Density：1 个主张 + 3 个支撑块 + 1 条边界/来源；超出下沉，不缩字号。
- Content：左：核心系统、门户/APP、BPM、数据模型与 Agent 平台；中：组织协同增量；右：人员、会议、文档、项目、任务与专业判断
- Evidence：input/outline/01-feishu-intro-p01-p13.md#P2
- Assets needed：input/outline/assets/material-library/p02-system-to-workplace.png
- Boundary：不使用“信息孤岛”或“系统不够好”等诊断措辞。

### P3 · born-from-complex-org

- Q0：证据页
- Q1：飞书首先是一套从复杂组织真实实践中长出来的工作方式。
- Q2 A：唯一主张/主结构｜字号 48–56px（证据数字可 72px）｜容器 页面一级 hero｜装饰 H Iron 4-corners 的主连线/主轴，最多一处克制渐变｜对齐 左或沿主轴｜字距 -0.02em｜字重 800
- Q2 B：2–4 个关键模块｜字号 28–32px｜容器 二级卡/轨道/层级｜装饰 1px 品牌色边框或色条｜对齐 左｜字距 -0.01em｜字重 700
- Q2 C：解释、证据、开放问题｜字号 20–24px｜容器 三级浅色 zone/窄带｜装饰 hairline/小标签｜对齐 左｜字距 normal｜字重 500
- Q2 D：来源、口径、模拟/权限边界｜字号 16–18px｜容器 底部注脚带｜装饰 无或单色提示点｜对齐 左｜字距 0.01em｜字重 500
- Q3：黑白框架先验证 H Iron 4-corners 的主次、留白与 1/3 眯眼焦点；不以缩字号换容量。
- Q4：深海军蓝底；飞书蓝/青/紫用于结构，平安红仅作风险与共品牌点缀；无 emoji、无伪造 Logo、无真实阴影
- Design intent：P3 是证据页，唯一重点是“飞书首先是一套从复杂组织真实实践中长出来的工作方式。”；以 H Iron 4-corners 形成一眼可复述的结构。
- Pattern：H Iron 4-corners
- Density：1 个主张 + 4 个支撑块 + 1 条边界/来源；超出下沉，不缩字号。
- Content：全球协作；快速增长；多业务并行；知识高速流动
- Evidence：input/outline/01-feishu-intro-p01-p13.md#P3；素材 ID:skechers-feishu-ai-platform-bytedance-origin
- Assets needed：input/outline/assets/material-library/p03-bytedance-origin.png
- Boundary：不展开品牌发展史。

### P4 · unified-work-entry

- Q0：方法论页
- Q1：同一身份、权限和上下文，让沟通、知识、业务与 AI 在同一工作现场汇合。
- Q2 A：唯一主张/主结构｜字号 48–56px（证据数字可 72px）｜容器 页面一级 hero｜装饰 hub-and-spoke product constellation 的主连线/主轴，最多一处克制渐变｜对齐 左或沿主轴｜字距 -0.02em｜字重 800
- Q2 B：2–4 个关键模块｜字号 28–32px｜容器 二级卡/轨道/层级｜装饰 1px 品牌色边框或色条｜对齐 左｜字距 -0.01em｜字重 700
- Q2 C：解释、证据、开放问题｜字号 20–24px｜容器 三级浅色 zone/窄带｜装饰 hairline/小标签｜对齐 左｜字距 normal｜字重 500
- Q2 D：来源、口径、模拟/权限边界｜字号 16–18px｜容器 底部注脚带｜装饰 无或单色提示点｜对齐 左｜字距 0.01em｜字重 500
- Q3：黑白框架先验证 hub-and-spoke product constellation 的主次、留白与 1/3 眯眼焦点；不以缩字号换容量。
- Q4：深海军蓝底；飞书蓝/青/紫用于结构，平安红仅作风险与共品牌点缀；无 emoji、无伪造 Logo、无真实阴影
- Design intent：P4 是方法论页，唯一重点是“同一身份、权限和上下文，让沟通、知识、业务与 AI 在同一工作现场汇合。”；以 hub-and-spoke product constellation 形成一眼可复述的结构。
- Pattern：hub-and-spoke product constellation
- Density：1 个主张 + 3 个支撑块 + 1 条边界/来源；超出下沉，不缩字号。
- Content：中心：统一工作入口；消息/会议/文档/知识库；多维表格/流程/低代码/AI
- Evidence：input/outline/01-feishu-intro-p01-p13.md#P4；素材 ID:shanghai-ai-closed-door-xuedong-20260623-slide-002
- Assets needed：input/outline/assets/material-library/p04-unified-work-platform.png；framework:assets/shared/feishu-products/
- Boundary：不做产品 Logo 墙。

### P5 · ai-in-every-work-layer

- Q0：证据页
- Q1：飞书 AI 覆盖创作、知识、数据、流程与开发，但本页只在通过当前性门禁后使用。
- Q2 A：唯一主张/主结构｜字号 48–56px（证据数字可 72px）｜容器 页面一级 hero｜装饰 layered capability bands 的主连线/主轴，最多一处克制渐变｜对齐 左或沿主轴｜字距 -0.02em｜字重 800
- Q2 B：2–4 个关键模块｜字号 28–32px｜容器 二级卡/轨道/层级｜装饰 1px 品牌色边框或色条｜对齐 左｜字距 -0.01em｜字重 700
- Q2 C：解释、证据、开放问题｜字号 20–24px｜容器 三级浅色 zone/窄带｜装饰 hairline/小标签｜对齐 左｜字距 normal｜字重 500
- Q2 D：来源、口径、模拟/权限边界｜字号 16–18px｜容器 底部注脚带｜装饰 无或单色提示点｜对齐 左｜字距 0.01em｜字重 500
- Q3：黑白框架先验证 layered capability bands 的主次、留白与 1/3 眯眼焦点；不以缩字号换容量。
- Q4：深海军蓝底；飞书蓝/青/紫用于结构，平安红仅作风险与共品牌点缀；无 emoji、无伪造 Logo、无真实阴影
- Design intent：P5 是证据页，唯一重点是“飞书 AI 覆盖创作、知识、数据、流程与开发，但本页只在通过当前性门禁后使用。”；以 layered capability bands 形成一眼可复述的结构。
- Pattern：layered capability bands
- Density：1 个主张 + 4 个支撑块 + 1 条边界/来源；超出下沉，不缩字号。
- Content：创作；知识；数据；流程；开发
- Evidence：input/outline/01-feishu-intro-p01-p13.md#P5；GATE:P5 必须确认最新版、可访问、可对客的产品版图；失败则删除事实性表述并转备份
- Assets needed：input/outline/assets/material-library/p05-ai-portfolio.png
- Boundary：不得沿用未核验的比较性、规模性或“当前产品组合”主张。

### P6 · org-context-action-loop

- Q0：结论页
- Q1：决定企业 AI 是否可用的，不只是模型，而是角色、权限、知识、流程与协作关系。
- Q2 A：唯一主张/主结构｜字号 48–56px（证据数字可 72px）｜容器 页面一级 hero｜装饰 two-side threshold bridge 的主连线/主轴，最多一处克制渐变｜对齐 左或沿主轴｜字距 -0.02em｜字重 800
- Q2 B：2–4 个关键模块｜字号 28–32px｜容器 二级卡/轨道/层级｜装饰 1px 品牌色边框或色条｜对齐 左｜字距 -0.01em｜字重 700
- Q2 C：解释、证据、开放问题｜字号 20–24px｜容器 三级浅色 zone/窄带｜装饰 hairline/小标签｜对齐 左｜字距 normal｜字重 500
- Q2 D：来源、口径、模拟/权限边界｜字号 16–18px｜容器 底部注脚带｜装饰 无或单色提示点｜对齐 左｜字距 0.01em｜字重 500
- Q3：黑白框架先验证 two-side threshold bridge 的主次、留白与 1/3 眯眼焦点；不以缩字号换容量。
- Q4：深海军蓝底；飞书蓝/青/紫用于结构，平安红仅作风险与共品牌点缀；无 emoji、无伪造 Logo、无真实阴影
- Design intent：P6 是结论页，唯一重点是“决定企业 AI 是否可用的，不只是模型，而是角色、权限、知识、流程与协作关系。”；以 two-side threshold bridge 形成一眼可复述的结构。
- Pattern：two-side threshold bridge
- Density：1 个主张 + 3 个支撑块 + 1 条边界/来源；超出下沉，不缩字号。
- Content：模型能力；组织上下文；行动闭环
- Evidence：input/outline/01-feishu-intro-p01-p13.md#P6；素材 ID:lark-pcg-2026-06-17-ai-landscape
- Assets needed：input/outline/assets/material-library/p06-org-ai-gap.png
- Boundary：只建立概念，不给平安下确定性诊断。

### P7 · management-deviation-demo

- Q0：证据页（正式 Demo）
- Q1：把重点项目偏差从“答案”推进到引用、责任人与行动。
- Q2 A：交互工作台主画布｜字号 36px｜容器 iframe 主舞台｜装饰 1px 蓝边+状态进度｜对齐 中｜字距 normal｜字重 700
- Q2 B：当前步骤与关键输出｜字号 24px｜容器 顶部步骤轨/侧栏｜装饰 蓝青状态色｜对齐 左｜字距 -0.01em｜字重 700
- Q2 C：引用、来源、责任与边界｜字号 20px｜容器 结果卡内部｜装饰 hairline/标签｜对齐 左｜字距 normal｜字重 500
- Q2 D：模拟数据与人工决定声明｜字号 16px｜容器 底部固定窄带｜装饰 橙色边界标｜对齐 左｜字距 0.01em｜字重 600
- Q3：先以黑白桌面应用壳验证三步交互与主焦点，再套飞书产品表面；iframe 失败时显示静态最终态。
- Q4：深海军蓝底；飞书蓝/青/紫用于结构，平安红仅作风险与共品牌点缀；无 emoji、无伪造 Logo、无真实阴影
- Design intent：P7 用真实可辨的飞书工作表面承载唯一固定路径，观众先看证据与行动，不看炫技。
- Pattern：desktop iframe evidence-to-action
- Density：1 个交互舞台 + 3 个固定状态 + 1 条边界声明；不增加自由问答。
- Content：汇总里程碑/依赖/待决策偏差；展开周报、会议纪要、项目状态引用；授权人员确认行动单、责任人与截止时间
- Evidence：input/outline/01-feishu-intro-p01-p13.md#P7；所有名称与数据均为模拟
- Assets needed：input/outline/assets/reference/p07-management-clone.png；required:离线可运行的固定三状态桌面原型；required:静态最终态降级图
- Boundary：不展示综合健康分、财务影响估算、经营预测；责任与行动由授权人员确认。

### P8 · meeting-to-task-experience

- Q0：方法论页（产品体验）
- Q1：一场会议中的决定自然进入文档、项目看板与有责任人的任务。
- Q2 A：交互工作台主画布｜字号 36px｜容器 iframe 主舞台｜装饰 1px 蓝边+状态进度｜对齐 中｜字距 normal｜字重 700
- Q2 B：当前步骤与关键输出｜字号 24px｜容器 顶部步骤轨/侧栏｜装饰 蓝青状态色｜对齐 左｜字距 -0.01em｜字重 700
- Q2 C：引用、来源、责任与边界｜字号 20px｜容器 结果卡内部｜装饰 hairline/标签｜对齐 左｜字距 normal｜字重 500
- Q2 D：模拟数据与人工决定声明｜字号 16px｜容器 底部固定窄带｜装饰 橙色边界标｜对齐 左｜字距 0.01em｜字重 600
- Q3：先以黑白桌面应用壳验证三步交互与主焦点，再套飞书产品表面；iframe 失败时显示静态最终态。
- Q4：深海军蓝底；飞书蓝/青/紫用于结构，平安红仅作风险与共品牌点缀；无 emoji、无伪造 Logo、无真实阴影
- Design intent：P8 用真实可辨的飞书工作表面承载唯一固定路径，观众先看证据与行动，不看炫技。
- Pattern：desktop iframe meeting-to-task
- Density：1 个交互舞台 + 3 个固定状态 + 1 条边界声明；不增加自由问答。
- Content：会议纪要捕获决策与分歧；纪要引用进入同一项目文档；变更同步看板并生成任务
- Evidence：input/outline/01-feishu-intro-p01-p13.md#P8；所有项目内容为模拟
- Assets needed：input/outline/assets/reference/p08-insurance-ai-pm.png；framework:飞书会议/飞书多维表格/飞书项目官方产品标识；required:60–70 秒固定路径产品体验原型
- Boundary：不是正式 Demo②；不做复杂 AI 问答，不证明已接入平安系统。

### P9 · enterprise-scale-proof

- Q0：证据页
- Q1：飞书具备持续服务大型企业的投入能力；如果证据门禁不过，本页整页跳过。
- Q2 A：唯一主张/主结构｜字号 48–56px（证据数字可 72px）｜容器 页面一级 hero｜装饰 evidence timeline with gate 的主连线/主轴，最多一处克制渐变｜对齐 左或沿主轴｜字距 -0.02em｜字重 800
- Q2 B：2–4 个关键模块｜字号 28–32px｜容器 二级卡/轨道/层级｜装饰 1px 品牌色边框或色条｜对齐 左｜字距 -0.01em｜字重 700
- Q2 C：解释、证据、开放问题｜字号 20–24px｜容器 三级浅色 zone/窄带｜装饰 hairline/小标签｜对齐 左｜字距 normal｜字重 500
- Q2 D：来源、口径、模拟/权限边界｜字号 16–18px｜容器 底部注脚带｜装饰 无或单色提示点｜对齐 左｜字距 0.01em｜字重 500
- Q3：黑白框架先验证 evidence timeline with gate 的主次、留白与 1/3 眯眼焦点；不以缩字号换容量。
- Q4：深海军蓝底；飞书蓝/青/紫用于结构，平安红仅作风险与共品牌点缀；无 emoji、无伪造 Logo、无真实阴影
- Design intent：P9 是证据页，唯一重点是“飞书具备持续服务大型企业的投入能力；如果证据门禁不过，本页整页跳过。”；以 evidence timeline with gate 形成一眼可复述的结构。
- Pattern：evidence timeline with gate
- Density：1 个主张 + 3 个支撑块 + 1 条边界/来源；超出下沉，不缩字号。
- Content：内部实践；规模化服务；持续投入
- Evidence：input/outline/01-feishu-intro-p01-p13.md#P9；GATE:P9 仅使用当前可对客、日期和口径可核验版本；失败则跳过，不口述截图数字
- Assets needed：input/outline/assets/material-library/p09-arr-history.png
- Boundary：不展开 ARR、竞争比较或未核验历史数字。

### P10 · financial-enterprise-evidence

- Q0：证据页
- Q1：两个可防守的复杂组织案例，比 Logo 墙更能证明金融与集团服务能力。
- Q2 A：唯一主张/主结构｜字号 48–56px（证据数字可 72px）｜容器 页面一级 hero｜装饰 paired evidence cases 的主连线/主轴，最多一处克制渐变｜对齐 左或沿主轴｜字距 -0.02em｜字重 800
- Q2 B：2–4 个关键模块｜字号 28–32px｜容器 二级卡/轨道/层级｜装饰 1px 品牌色边框或色条｜对齐 左｜字距 -0.01em｜字重 700
- Q2 C：解释、证据、开放问题｜字号 20–24px｜容器 三级浅色 zone/窄带｜装饰 hairline/小标签｜对齐 左｜字距 normal｜字重 500
- Q2 D：来源、口径、模拟/权限边界｜字号 16–18px｜容器 底部注脚带｜装饰 无或单色提示点｜对齐 左｜字距 0.01em｜字重 500
- Q3：黑白框架先验证 paired evidence cases 的主次、留白与 1/3 眯眼焦点；不以缩字号换容量。
- Q4：深海军蓝底；飞书蓝/青/紫用于结构，平安红仅作风险与共品牌点缀；无 emoji、无伪造 Logo、无真实阴影
- Design intent：P10 是证据页，唯一重点是“两个可防守的复杂组织案例，比 Logo 墙更能证明金融与集团服务能力。”；以 paired evidence cases 形成一眼可复述的结构。
- Pattern：paired evidence cases
- Density：1 个主张 + 2 个支撑块 + 1 条边界/来源；超出下沉，不缩字号。
- Content：案例 A：金融机构类型—使用场景—组织复杂度—公开证据边界；案例 B：大型集团类型—使用场景—组织复杂度—公开证据边界
- Evidence：input/outline/01-feishu-intro-p01-p13.md#P10；GATE:P10 客户名称、Logo、引语、结果数字逐项授权；未确认一律匿名且不造数字
- Assets needed：input/outline/assets/material-library/p10-financial-clients.png；input/outline/assets/reference/p10-customer-cases.png
- Boundary：不得保留未授权 Logo 墙。

### P11 · security-lifecycle

- Q0：方法论页
- Q1：安全从身份到合规贯穿数据全生命周期，而不是销售附页。
- Q2 A：唯一主张/主结构｜字号 48–56px（证据数字可 72px）｜容器 页面一级 hero｜装饰 7-stage lifecycle rail + proof strip 的主连线/主轴，最多一处克制渐变｜对齐 左或沿主轴｜字距 -0.02em｜字重 800
- Q2 B：2–4 个关键模块｜字号 28–32px｜容器 二级卡/轨道/层级｜装饰 1px 品牌色边框或色条｜对齐 左｜字距 -0.01em｜字重 700
- Q2 C：解释、证据、开放问题｜字号 20–24px｜容器 三级浅色 zone/窄带｜装饰 hairline/小标签｜对齐 左｜字距 normal｜字重 500
- Q2 D：来源、口径、模拟/权限边界｜字号 16–18px｜容器 底部注脚带｜装饰 无或单色提示点｜对齐 左｜字距 0.01em｜字重 500
- Q3：黑白框架先验证 7-stage lifecycle rail + proof strip 的主次、留白与 1/3 眯眼焦点；不以缩字号换容量。
- Q4：深海军蓝底；飞书蓝/青/紫用于结构，平安红仅作风险与共品牌点缀；无 emoji、无伪造 Logo、无真实阴影
- Design intent：P11 是方法论页，唯一重点是“安全从身份到合规贯穿数据全生命周期，而不是销售附页。”；以 7-stage lifecycle rail + proof strip 形成一眼可复述的结构。
- Pattern：7-stage lifecycle rail + proof strip
- Density：1 个主张 + 4 个支撑块 + 1 条边界/来源；超出下沉，不缩字号。
- Content：身份；终端；传输；存储；访问；审计；合规
- Evidence：input/outline/01-feishu-intro-p01-p13.md#P11；认证标识只保留已确认、可对客版本
- Assets needed：input/outline/assets/material-library/p11-data-security.png；input/outline/assets/material-library/p11-global-compliance.png
- Boundary：不做证书墙，不延伸未核验安全能力。

### P12 · ai-identity-data-boundary

- Q0：方法论页
- Q1：用户身份、应用/服务身份与业务数据域必须分别授权、留痕和撤销。
- Q2 A：唯一主张/主结构｜字号 48–56px（证据数字可 72px）｜容器 页面一级 hero｜装饰 three-domain governance matrix 的主连线/主轴，最多一处克制渐变｜对齐 左或沿主轴｜字距 -0.02em｜字重 800
- Q2 B：2–4 个关键模块｜字号 28–32px｜容器 二级卡/轨道/层级｜装饰 1px 品牌色边框或色条｜对齐 左｜字距 -0.01em｜字重 700
- Q2 C：解释、证据、开放问题｜字号 20–24px｜容器 三级浅色 zone/窄带｜装饰 hairline/小标签｜对齐 左｜字距 normal｜字重 500
- Q2 D：来源、口径、模拟/权限边界｜字号 16–18px｜容器 底部注脚带｜装饰 无或单色提示点｜对齐 左｜字距 0.01em｜字重 500
- Q3：黑白框架先验证 three-domain governance matrix 的主次、留白与 1/3 眯眼焦点；不以缩字号换容量。
- Q4：深海军蓝底；飞书蓝/青/紫用于结构，平安红仅作风险与共品牌点缀；无 emoji、无伪造 Logo、无真实阴影
- Design intent：P12 是方法论页，唯一重点是“用户身份、应用/服务身份与业务数据域必须分别授权、留痕和撤销。”；以 three-domain governance matrix 形成一眼可复述的结构。
- Pattern：three-domain governance matrix
- Density：1 个主张 + 3 个支撑块 + 1 条边界/来源；超出下沉，不缩字号。
- Content：谁在调用/代表谁；为哪个目的/读取哪些最小字段；如何引用、拦截、记录、审计与撤销
- Evidence：input/outline/01-feishu-intro-p01-p13.md#P12
- Assets needed：input/outline/assets/reference/p12-ai-permission-security.png
- Boundary：不得把用户权限继承概括为所有 AI 场景默认事实；部署、模型、网络与数据流向保持开放。

### P13 · new-org-work-model

- Q0：结论页
- Q1：飞书让人、知识、业务系统、AI 与行动闭环在同一工作现场汇合。
- Q2 A：唯一主张/主结构｜字号 48–56px（证据数字可 72px）｜容器 页面一级 hero｜装饰 five-node convergence 的主连线/主轴，最多一处克制渐变｜对齐 左或沿主轴｜字距 -0.02em｜字重 800
- Q2 B：2–4 个关键模块｜字号 28–32px｜容器 二级卡/轨道/层级｜装饰 1px 品牌色边框或色条｜对齐 左｜字距 -0.01em｜字重 700
- Q2 C：解释、证据、开放问题｜字号 20–24px｜容器 三级浅色 zone/窄带｜装饰 hairline/小标签｜对齐 左｜字距 normal｜字重 500
- Q2 D：来源、口径、模拟/权限边界｜字号 16–18px｜容器 底部注脚带｜装饰 无或单色提示点｜对齐 左｜字距 0.01em｜字重 500
- Q3：黑白框架先验证 five-node convergence 的主次、留白与 1/3 眯眼焦点；不以缩字号换容量。
- Q4：深海军蓝底；飞书蓝/青/紫用于结构，平安红仅作风险与共品牌点缀；无 emoji、无伪造 Logo、无真实阴影
- Design intent：P13 是结论页，唯一重点是“飞书让人、知识、业务系统、AI 与行动闭环在同一工作现场汇合。”；以 five-node convergence 形成一眼可复述的结构。
- Pattern：five-node convergence
- Density：1 个主张 + 4 个支撑块 + 1 条边界/来源；超出下沉，不缩字号。
- Content：人；知识；业务系统；AI；行动闭环
- Evidence：input/outline/01-feishu-intro-p01-p13.md#P13
- Assets needed：无新增资产；使用 framework 结构原语
- Boundary：不引入新产品信息，只完成第一章收口。

### P14 · pingan-production-ai-proof

- Q0：证据页
- Q1：平安已形成员工采用—Agent 建设—模型调用—生产结果的规模化 AI 证据链。
- Q2 A：唯一主张/主结构｜字号 48–56px（证据数字可 72px）｜容器 页面一级 hero｜装饰 four-beat evidence chain 的主连线/主轴，最多一处克制渐变｜对齐 左或沿主轴｜字距 -0.02em｜字重 800
- Q2 B：2–4 个关键模块｜字号 28–32px｜容器 二级卡/轨道/层级｜装饰 1px 品牌色边框或色条｜对齐 左｜字距 -0.01em｜字重 700
- Q2 C：解释、证据、开放问题｜字号 20–24px｜容器 三级浅色 zone/窄带｜装饰 hairline/小标签｜对齐 左｜字距 normal｜字重 500
- Q2 D：来源、口径、模拟/权限边界｜字号 16–18px｜容器 底部注脚带｜装饰 无或单色提示点｜对齐 左｜字距 0.01em｜字重 500
- Q3：黑白框架先验证 four-beat evidence chain 的主次、留白与 1/3 眯眼焦点；不以缩字号换容量。
- Q4：深海军蓝底；飞书蓝/青/紫用于结构，平安红仅作风险与共品牌点缀；无 emoji、无伪造 Logo、无真实阴影
- Design intent：P14 是证据页，唯一重点是“平安已形成员工采用—Agent 建设—模型调用—生产结果的规模化 AI 证据链。”；以 four-beat evidence chain 形成一眼可复述的结构。
- Pattern：four-beat evidence chain
- Density：1 个主张 + 4 个支撑块 + 1 条边界/来源；超出下沉，不缩字号。
- Content：超过 23 万名集团员工使用内部 AI agent 平台；超过 7 万个 AI agent 应用；2025 年 36.5 亿次 AI 模型调用；94% 寿险保单秒级核保；闪赔占比 59%；AI 坐席占客服量 80%
- Evidence：平安 2025 年年度报告英文版 PDF 第34–35页:https://group.pingan.com/resource/pingan/IR-Docs/2026/pingan-ar25-report.pdf；GATE:P14 对客前复核版本、页码、年份、口径；不得混入 2026Q1
- Assets needed：无新增资产；使用 framework 结构原语
- Boundary：员工口径不得改写为代理人或全部一线人员。

### P15 · not-the-twelfth-app

- Q0：对比页（确定性走查）
- Q1：专业 APP 继续办理交易，飞书只汇聚经授权的事件、待办、知识与协同状态。
- Q2 A：交互工作台主画布｜字号 36px｜容器 iframe 主舞台｜装饰 1px 蓝边+状态进度｜对齐 中｜字距 normal｜字重 700
- Q2 B：当前步骤与关键输出｜字号 24px｜容器 顶部步骤轨/侧栏｜装饰 蓝青状态色｜对齐 左｜字距 -0.01em｜字重 700
- Q2 C：引用、来源、责任与边界｜字号 20px｜容器 结果卡内部｜装饰 hairline/标签｜对齐 左｜字距 normal｜字重 500
- Q2 D：模拟数据与人工决定声明｜字号 16px｜容器 底部固定窄带｜装饰 橙色边界标｜对齐 左｜字距 0.01em｜字重 600
- Q3：先以黑白桌面应用壳验证三步交互与主焦点，再套飞书产品表面；iframe 失败时显示静态最终态。
- Q4：深海军蓝底；飞书蓝/青/紫用于结构，平安红仅作风险与共品牌点缀；无 emoji、无伪造 Logo、无真实阴影
- Design intent：P15 用真实可辨的飞书工作表面承载唯一固定路径，观众先看证据与行动，不看炫技。
- Pattern：desktop iframe authorized-workbench
- Density：1 个交互舞台 + 3 个固定状态 + 1 条边界声明；不增加自由问答。
- Content：打开今日三件事；展开来源、截止时间与协同人；去原系统办理
- Evidence：input/outline/02-pingan-command-p14-p19.md#P15；个体样本，不代表全体使用口径
- Assets needed：input/outline/assets/reference/p15-frontline-workbench-wireframe.png；required:30–40 秒固定三步走查原型
- Boundary：不是第四个正式 Demo；不展示跨法人画像，不假设银行/证券/保险/医疗数据可直接汇聚。

### P16 · business-ai-not-org-intelligence

- Q0：对比页
- Q1：模型、Agent 和系统规模化，不会自动生成共同上下文、责任行动与授权复盘。
- Q2 A：唯一主张/主结构｜字号 48–56px（证据数字可 72px）｜容器 页面一级 hero｜装饰 D Boundary band + not-equal bridge 的主连线/主轴，最多一处克制渐变｜对齐 左或沿主轴｜字距 -0.02em｜字重 800
- Q2 B：2–4 个关键模块｜字号 28–32px｜容器 二级卡/轨道/层级｜装饰 1px 品牌色边框或色条｜对齐 左｜字距 -0.01em｜字重 700
- Q2 C：解释、证据、开放问题｜字号 20–24px｜容器 三级浅色 zone/窄带｜装饰 hairline/小标签｜对齐 左｜字距 normal｜字重 500
- Q2 D：来源、口径、模拟/权限边界｜字号 16–18px｜容器 底部注脚带｜装饰 无或单色提示点｜对齐 左｜字距 0.01em｜字重 500
- Q3：黑白框架先验证 D Boundary band + not-equal bridge 的主次、留白与 1/3 眯眼焦点；不以缩字号换容量。
- Q4：深海军蓝底；飞书蓝/青/紫用于结构，平安红仅作风险与共品牌点缀；无 emoji、无伪造 Logo、无真实阴影
- Design intent：P16 是对比页，唯一重点是“模型、Agent 和系统规模化，不会自动生成共同上下文、责任行动与授权复盘。”；以 D Boundary band + not-equal bridge 形成一眼可复述的结构。
- Pattern：D Boundary band + not-equal bridge
- Density：1 个主张 + 3 个支撑块 + 1 条边界/来源；超出下沉，不缩字号。
- Content：左：模型/Agent/系统/场景已规模化；中：不自然等于；右：共同上下文/责任行动/可授权复盘
- Evidence：input/outline/02-pingan-command-p14-p19.md#P16；本页问题均为共同验证假设
- Assets needed：input/outline/assets/material-library/p06-org-ai-gap.png
- Boundary：不声称平安已确认存在内部问题。

### P17 · four-org-seams

- Q0：现象呈现页
- Q1：跨组织事项天然没有单一系统负责到底，四类接缝值得共同验证。
- Q2 A：唯一主张/主结构｜字号 48–56px（证据数字可 72px）｜容器 页面一级 hero｜装饰 H Iron 4-corners 的主连线/主轴，最多一处克制渐变｜对齐 左或沿主轴｜字距 -0.02em｜字重 800
- Q2 B：2–4 个关键模块｜字号 28–32px｜容器 二级卡/轨道/层级｜装饰 1px 品牌色边框或色条｜对齐 左｜字距 -0.01em｜字重 700
- Q2 C：解释、证据、开放问题｜字号 20–24px｜容器 三级浅色 zone/窄带｜装饰 hairline/小标签｜对齐 左｜字距 normal｜字重 500
- Q2 D：来源、口径、模拟/权限边界｜字号 16–18px｜容器 底部注脚带｜装饰 无或单色提示点｜对齐 左｜字距 0.01em｜字重 500
- Q3：黑白框架先验证 H Iron 4-corners 的主次、留白与 1/3 眯眼焦点；不以缩字号换容量。
- Q4：深海军蓝底；飞书蓝/青/紫用于结构，平安红仅作风险与共品牌点缀；无 emoji、无伪造 Logo、无真实阴影
- Design intent：P17 是现象呈现页，唯一重点是“跨组织事项天然没有单一系统负责到底，四类接缝值得共同验证。”；以 H Iron 4-corners 形成一眼可复述的结构。
- Pattern：H Iron 4-corners
- Density：1 个主张 + 4 个支撑块 + 1 条边界/来源；超出下沉，不缩字号。
- Content：战略↔执行；洞察↔行动；专业↔规模；创新↔治理
- Evidence：input/outline/02-pingan-command-p14-p19.md#P17；四类均标“共同验证假设”
- Assets needed：无新增资产；使用 framework 结构原语
- Boundary：不展示未经证实的痛点数字。

### P18 · org-ai-collaboration-layer

- Q0：方法论页
- Q1：飞书不替门户、BPM、业务 APP 或 Agent 平台，而把授权上下文、人、行动与复盘组织在同一工作现场。
- Q2 A：唯一主张/主结构｜字号 48–56px（证据数字可 72px）｜容器 页面一级 hero｜装饰 layered architecture + comparison rail 的主连线/主轴，最多一处克制渐变｜对齐 左或沿主轴｜字距 -0.02em｜字重 800
- Q2 B：2–4 个关键模块｜字号 28–32px｜容器 二级卡/轨道/层级｜装饰 1px 品牌色边框或色条｜对齐 左｜字距 -0.01em｜字重 700
- Q2 C：解释、证据、开放问题｜字号 20–24px｜容器 三级浅色 zone/窄带｜装饰 hairline/小标签｜对齐 左｜字距 normal｜字重 500
- Q2 D：来源、口径、模拟/权限边界｜字号 16–18px｜容器 底部注脚带｜装饰 无或单色提示点｜对齐 左｜字距 0.01em｜字重 500
- Q3：黑白框架先验证 layered architecture + comparison rail 的主次、留白与 1/3 眯眼焦点；不以缩字号换容量。
- Q4：深海军蓝底；飞书蓝/青/紫用于结构，平安红仅作风险与共品牌点缀；无 emoji、无伪造 Logo、无真实阴影
- Design intent：P18 是方法论页，唯一重点是“飞书不替门户、BPM、业务 APP 或 Agent 平台，而把授权上下文、人、行动与复盘组织在同一工作现场。”；以 layered architecture + comparison rail 形成一眼可复述的结构。
- Pattern：layered architecture + comparison rail
- Density：1 个主张 + 4 个支撑块 + 1 条边界/来源；超出下沉，不缩字号。
- Content：上：组织角色；中：身份授权、事件状态、会议文档项目、跨部门行动、深链、复盘资产；下：核心系统/门户APP/BPM/数据模型/Agent平台/客户入口；右：为什么不是现有门户/BPM/Agent平台
- Evidence：input/outline/02-pingan-command-p14-p19.md#P18
- Assets needed：input/outline/assets/material-library/p04-unified-work-platform.png
- Boundary：办理动作返回原系统；不替代交易和专业处理。

### P19 · progressive-access-levels

- Q0：方法论页
- Q1：先模拟与通知深链，再到最小事件状态，最后才讨论经审批上下文与受控行动。
- Q2 A：唯一主张/主结构｜字号 48–56px（证据数字可 72px）｜容器 页面一级 hero｜装饰 I 4-level progressive pipeline + open-question rail 的主连线/主轴，最多一处克制渐变｜对齐 左或沿主轴｜字距 -0.02em｜字重 800
- Q2 B：2–4 个关键模块｜字号 28–32px｜容器 二级卡/轨道/层级｜装饰 1px 品牌色边框或色条｜对齐 左｜字距 -0.01em｜字重 700
- Q2 C：解释、证据、开放问题｜字号 20–24px｜容器 三级浅色 zone/窄带｜装饰 hairline/小标签｜对齐 左｜字距 normal｜字重 500
- Q2 D：来源、口径、模拟/权限边界｜字号 16–18px｜容器 底部注脚带｜装饰 无或单色提示点｜对齐 左｜字距 0.01em｜字重 500
- Q3：黑白框架先验证 I 4-level progressive pipeline + open-question rail 的主次、留白与 1/3 眯眼焦点；不以缩字号换容量。
- Q4：深海军蓝底；飞书蓝/青/紫用于结构，平安红仅作风险与共品牌点缀；无 emoji、无伪造 Logo、无真实阴影
- Design intent：P19 是方法论页，唯一重点是“先模拟与通知深链，再到最小事件状态，最后才讨论经审批上下文与受控行动。”；以 I 4-level progressive pipeline + open-question rail 形成一眼可复述的结构。
- Pattern：I 4-level progressive pipeline + open-question rail
- Density：1 个主张 + 4 个支撑块 + 1 条边界/来源；超出下沉，不缩字号。
- Content：L0 完全模拟；L1 身份、通知与深链；L2 最小必要事件与状态；L3 经审批上下文与受控行动；开放问题：身份映射/数据域字段/部署模型网络/日志审计撤销
- Evidence：input/outline/02-pingan-command-p14-p19.md#P19
- Assets needed：input/outline/assets/material-library/p19-deployment.png；input/outline/assets/reference/p19-progressive-access.png
- Boundary：四级不是实施承诺；专业决定始终由授权人员完成。

### P20 · three-value-loops

- Q0：方法论页
- Q1：经营决策、产品创新、专业判断共用同一套上下文—AI—人—行动—资产机制。
- Q2 A：唯一主张/主结构｜字号 48–56px（证据数字可 72px）｜容器 页面一级 hero｜装饰 A 3+1 hero pattern 的主连线/主轴，最多一处克制渐变｜对齐 左或沿主轴｜字距 -0.02em｜字重 800
- Q2 B：2–4 个关键模块｜字号 28–32px｜容器 二级卡/轨道/层级｜装饰 1px 品牌色边框或色条｜对齐 左｜字距 -0.01em｜字重 700
- Q2 C：解释、证据、开放问题｜字号 20–24px｜容器 三级浅色 zone/窄带｜装饰 hairline/小标签｜对齐 左｜字距 normal｜字重 500
- Q2 D：来源、口径、模拟/权限边界｜字号 16–18px｜容器 底部注脚带｜装饰 无或单色提示点｜对齐 左｜字距 0.01em｜字重 500
- Q3：黑白框架先验证 A 3+1 hero pattern 的主次、留白与 1/3 眯眼焦点；不以缩字号换容量。
- Q4：深海军蓝底；飞书蓝/青/紫用于结构，平安红仅作风险与共品牌点缀；无 emoji、无伪造 Logo、无真实阴影
- Design intent：P20 是方法论页，唯一重点是“经营决策、产品创新、专业判断共用同一套上下文—AI—人—行动—资产机制。”；以 A 3+1 hero pattern 形成一眼可复述的结构。
- Pattern：A 3+1 hero pattern
- Density：1 个主张 + 4 个支撑块 + 1 条边界/来源；超出下沉，不缩字号。
- Content：经营决策闭环；产品创新闭环；专业判断闭环；共同底座：事实与知识→AI识别→人在回路→协同行动→组织资产
- Evidence：input/outline/03-value-loops-p20-p25.md#P20
- Assets needed：input/outline/assets/material-library/p20-three-loops-source.png
- Boundary：不是场景目录。

### P21 · management-responsibility-loop

- Q0：方法论页
- Q1：经营界面的价值不止查到答案，而是把异常推进为责任、行动与复盘。
- Q2 A：唯一主张/主结构｜字号 48–56px（证据数字可 72px）｜容器 页面一级 hero｜装饰 four-stage flywheel + KPI strip 的主连线/主轴，最多一处克制渐变｜对齐 左或沿主轴｜字距 -0.02em｜字重 800
- Q2 B：2–4 个关键模块｜字号 28–32px｜容器 二级卡/轨道/层级｜装饰 1px 品牌色边框或色条｜对齐 左｜字距 -0.01em｜字重 700
- Q2 C：解释、证据、开放问题｜字号 20–24px｜容器 三级浅色 zone/窄带｜装饰 hairline/小标签｜对齐 左｜字距 normal｜字重 500
- Q2 D：来源、口径、模拟/权限边界｜字号 16–18px｜容器 底部注脚带｜装饰 无或单色提示点｜对齐 左｜字距 0.01em｜字重 500
- Q3：黑白框架先验证 four-stage flywheel + KPI strip 的主次、留白与 1/3 眯眼焦点；不以缩字号换容量。
- Q4：深海军蓝底；飞书蓝/青/紫用于结构，平安红仅作风险与共品牌点缀；无 emoji、无伪造 Logo、无真实阴影
- Design intent：P21 是方法论页，唯一重点是“经营界面的价值不止查到答案，而是把异常推进为责任、行动与复盘。”；以 four-stage flywheel + KPI strip 形成一眼可复述的结构。
- Pattern：four-stage flywheel + KPI strip
- Density：1 个主张 + 4 个支撑块 + 1 条边界/来源；超出下沉，不缩字号。
- Content：事实汇聚；异常解释；组织推动；复盘学习；指标：偏差到责任人时间/关键决策等待时长/行动按期闭环率
- Evidence：input/outline/03-value-loops-p20-p25.md#P21
- Assets needed：input/outline/assets/material-library/p21-management-flywheel.png；input/outline/assets/reference/p21-management-dashboard.png
- Boundary：不再次操作 P7 Demo，不填未经基线验证的目标值。

### P22 · insurance-product-demo

- Q0：证据页（正式 Demo）
- Q1：一项假设变更如何影响依赖、评审材料与跨部门责任行动。
- Q2 A：交互工作台主画布｜字号 36px｜容器 iframe 主舞台｜装饰 1px 蓝边+状态进度｜对齐 中｜字距 normal｜字重 700
- Q2 B：当前步骤与关键输出｜字号 24px｜容器 顶部步骤轨/侧栏｜装饰 蓝青状态色｜对齐 左｜字距 -0.01em｜字重 700
- Q2 C：引用、来源、责任与边界｜字号 20px｜容器 结果卡内部｜装饰 hairline/标签｜对齐 左｜字距 normal｜字重 500
- Q2 D：模拟数据与人工决定声明｜字号 16px｜容器 底部固定窄带｜装饰 橙色边界标｜对齐 左｜字距 0.01em｜字重 600
- Q3：先以黑白桌面应用壳验证三步交互与主焦点，再套飞书产品表面；iframe 失败时显示静态最终态。
- Q4：深海军蓝底；飞书蓝/青/紫用于结构，平安红仅作风险与共品牌点缀；无 emoji、无伪造 Logo、无真实阴影
- Design intent：P22 用真实可辨的飞书工作表面承载唯一固定路径，观众先看证据与行动，不看炫技。
- Pattern：desktop iframe change-impact-to-action
- Density：1 个交互舞台 + 3 个固定状态 + 1 条边界声明；不增加自由问答。
- Content：打开统一版本并看到假设变更；展开依赖、待决策项和引用；生成评审包与行动清单
- Evidence：input/outline/03-value-loops-p20-p25.md#P22；所有项目、名称、数字与材料均为模拟
- Assets needed：input/outline/assets/material-library/p22-product-innovation.png；input/outline/assets/reference/p22-product-innovation-demo.png；required:离线固定三状态桌面原型；required:静态最终态降级图
- Boundary：不自由输入、不切项目；不替代项目负责人，不承诺提升 NBV。

### P23 · expert-judgement-path

- Q0：方法论页
- Q1：复杂理赔需要沉淀可解释、可引用、可校正的联合研判路径，而不是通用答案库。
- Q2 A：唯一主张/主结构｜字号 48–56px（证据数字可 72px）｜容器 页面一级 hero｜装饰 I 4-step judgement pipeline 的主连线/主轴，最多一处克制渐变｜对齐 左或沿主轴｜字距 -0.02em｜字重 800
- Q2 B：2–4 个关键模块｜字号 28–32px｜容器 二级卡/轨道/层级｜装饰 1px 品牌色边框或色条｜对齐 左｜字距 -0.01em｜字重 700
- Q2 C：解释、证据、开放问题｜字号 20–24px｜容器 三级浅色 zone/窄带｜装饰 hairline/小标签｜对齐 左｜字距 normal｜字重 500
- Q2 D：来源、口径、模拟/权限边界｜字号 16–18px｜容器 底部注脚带｜装饰 无或单色提示点｜对齐 左｜字距 0.01em｜字重 500
- Q3：黑白框架先验证 I 4-step judgement pipeline 的主次、留白与 1/3 眯眼焦点；不以缩字号换容量。
- Q4：深海军蓝底；飞书蓝/青/紫用于结构，平安红仅作风险与共品牌点缀；无 emoji、无伪造 Logo、无真实阴影
- Design intent：P23 是方法论页，唯一重点是“复杂理赔需要沉淀可解释、可引用、可校正的联合研判路径，而不是通用答案库。”；以 I 4-step judgement pipeline 形成一眼可复述的结构。
- Pattern：I 4-step judgement pipeline
- Density：1 个主张 + 4 个支撑块 + 1 条边界/来源；超出下沉，不缩字号。
- Content：权威条款与规则；复杂理赔案例；人机联合研判；反馈校正
- Evidence：input/outline/03-value-loops-p20-p25.md#P23
- Assets needed：无新增资产；使用 framework 结构原语
- Boundary：不输出赔付或拒付结论。

### P24 · medical-claims-demo

- Q0：证据页（正式 Demo）
- Q1：AI 组织事实、问题树、引用与补证协同，最终决定仍由授权理赔人员作出。
- Q2 A：交互工作台主画布｜字号 36px｜容器 iframe 主舞台｜装饰 1px 蓝边+状态进度｜对齐 中｜字距 normal｜字重 700
- Q2 B：当前步骤与关键输出｜字号 24px｜容器 顶部步骤轨/侧栏｜装饰 蓝青状态色｜对齐 左｜字距 -0.01em｜字重 700
- Q2 C：引用、来源、责任与边界｜字号 20px｜容器 结果卡内部｜装饰 hairline/标签｜对齐 左｜字距 normal｜字重 500
- Q2 D：模拟数据与人工决定声明｜字号 16px｜容器 底部固定窄带｜装饰 橙色边界标｜对齐 左｜字距 0.01em｜字重 600
- Q3：先以黑白桌面应用壳验证三步交互与主焦点，再套飞书产品表面；iframe 失败时显示静态最终态。
- Q4：深海军蓝底；飞书蓝/青/紫用于结构，平安红仅作风险与共品牌点缀；无 emoji、无伪造 Logo、无真实阴影
- Design intent：P24 用真实可辨的飞书工作表面承载唯一固定路径，观众先看证据与行动，不看炫技。
- Pattern：desktop iframe question-tree-and-evidence
- Density：1 个交互舞台 + 3 个固定状态 + 1 条边界声明；不增加自由问答。
- Content：生成保障责任/时间线/材料一致性/异常信号问题树；展开条款、理赔规则、相似案例引用；生成待补证据、协同部门与升级建议
- Evidence：input/outline/03-value-loops-p20-p25.md#P24；所有案件、材料、条款引用与协同信息均为模拟
- Assets needed：input/outline/assets/reference/p24-underwriting-judgement.png；required:离线固定三状态桌面原型；required:静态最终态降级图
- Boundary：只讲医疗险理赔；不出现核保、定价、自动拒赔、建议赔付金额；不输出赔付或拒付结论。

### P25 · value-measurement-chain

- Q0：方法论页
- Q1：短周期先测可归因的组织行为变化，再观察运营结果与长期贡献。
- Q2 A：唯一主张/主结构｜字号 48–56px（证据数字可 72px）｜容器 页面一级 hero｜装饰 three-layer causal ladder 的主连线/主轴，最多一处克制渐变｜对齐 左或沿主轴｜字距 -0.02em｜字重 800
- Q2 B：2–4 个关键模块｜字号 28–32px｜容器 二级卡/轨道/层级｜装饰 1px 品牌色边框或色条｜对齐 左｜字距 -0.01em｜字重 700
- Q2 C：解释、证据、开放问题｜字号 20–24px｜容器 三级浅色 zone/窄带｜装饰 hairline/小标签｜对齐 左｜字距 normal｜字重 500
- Q2 D：来源、口径、模拟/权限边界｜字号 16–18px｜容器 底部注脚带｜装饰 无或单色提示点｜对齐 左｜字距 0.01em｜字重 500
- Q3：黑白框架先验证 three-layer causal ladder 的主次、留白与 1/3 眯眼焦点；不以缩字号换容量。
- Q4：深海军蓝底；飞书蓝/青/紫用于结构，平安红仅作风险与共品牌点缀；无 emoji、无伪造 Logo、无真实阴影
- Design intent：P25 是方法论页，唯一重点是“短周期先测可归因的组织行为变化，再观察运营结果与长期贡献。”；以 three-layer causal ladder 形成一眼可复述的结构。
- Pattern：three-layer causal ladder
- Density：1 个主张 + 4 个支撑块 + 1 条边界/来源；超出下沉，不缩字号。
- Content：经营：偏差到责任人时间/决策等待/行动按期闭环；创新：变更到影响识别/评审前风险发现/返工次数；理赔：问题树补全/引用可验证/补证升级等待；长期只观察 NBV、客户体验、效率、风险与合规质量
- Evidence：input/outline/03-value-loops-p20-p25.md#P25；每项需写数据来源与口径 Owner
- Assets needed：input/outline/assets/material-library/p25-value-onepage.png
- Boundary：不预设周期和目标，不建立工具使用与 NBV 的简单因果。

### P26 · scenario-selection-principles

- Q0：方法论页
- Q1：用高层相关、跨越接缝、低侵入、可度量四条原则共同筛场景，而不是外部替平安排序。
- Q2 A：唯一主张/主结构｜字号 48–56px（证据数字可 72px）｜容器 页面一级 hero｜装饰 four-principle filter + equal trigger tags 的主连线/主轴，最多一处克制渐变｜对齐 左或沿主轴｜字距 -0.02em｜字重 800
- Q2 B：2–4 个关键模块｜字号 28–32px｜容器 二级卡/轨道/层级｜装饰 1px 品牌色边框或色条｜对齐 左｜字距 -0.01em｜字重 700
- Q2 C：解释、证据、开放问题｜字号 20–24px｜容器 三级浅色 zone/窄带｜装饰 hairline/小标签｜对齐 左｜字距 normal｜字重 500
- Q2 D：来源、口径、模拟/权限边界｜字号 16–18px｜容器 底部注脚带｜装饰 无或单色提示点｜对齐 左｜字距 0.01em｜字重 500
- Q3：黑白框架先验证 four-principle filter + equal trigger tags 的主次、留白与 1/3 眯眼焦点；不以缩字号换容量。
- Q4：深海军蓝底；飞书蓝/青/紫用于结构，平安红仅作风险与共品牌点缀；无 emoji、无伪造 Logo、无真实阴影
- Design intent：P26 是方法论页，唯一重点是“用高层相关、跨越接缝、低侵入、可度量四条原则共同筛场景，而不是外部替平安排序。”；以 four-principle filter + equal trigger tags 形成一眼可复述的结构。
- Pattern：four-principle filter + equal trigger tags
- Density：1 个主张 + 4 个支撑块 + 1 条边界/来源；超出下沉，不缩字号。
- Content：高层相关；跨越接缝；低侵入；可度量；讨论触发器：战略/医养融合项目、经营协同、专业协同
- Evidence：input/outline/04-next-step-p26-p28.md#P26
- Assets needed：无新增资产；使用 framework 结构原语
- Boundary：三个候选方向等权，不设推荐高亮。

### P27 · diagnostic-next-step

- Q0：结论页
- Q1：首次拜访只请求一个最小承诺：指定窗口，并判断是否值得安排一次 90 分钟诊断。
- Q2 A：唯一主张/主结构｜字号 48–56px（证据数字可 72px）｜容器 页面一级 hero｜装饰 cta-box + four-field action rail 的主连线/主轴，最多一处克制渐变｜对齐 左或沿主轴｜字距 -0.02em｜字重 800
- Q2 B：2–4 个关键模块｜字号 28–32px｜容器 二级卡/轨道/层级｜装饰 1px 品牌色边框或色条｜对齐 左｜字距 -0.01em｜字重 700
- Q2 C：解释、证据、开放问题｜字号 20–24px｜容器 三级浅色 zone/窄带｜装饰 hairline/小标签｜对齐 左｜字距 normal｜字重 500
- Q2 D：来源、口径、模拟/权限边界｜字号 16–18px｜容器 底部注脚带｜装饰 无或单色提示点｜对齐 左｜字距 0.01em｜字重 500
- Q3：黑白框架先验证 cta-box + four-field action rail 的主次、留白与 1/3 眯眼焦点；不以缩字号换容量。
- Q4：深海军蓝底；飞书蓝/青/紫用于结构，平安红仅作风险与共品牌点缀；无 emoji、无伪造 Logo、无真实阴影
- Design intent：P27 是结论页，唯一重点是“首次拜访只请求一个最小承诺：指定窗口，并判断是否值得安排一次 90 分钟诊断。”；以 cta-box + four-field action rail 形成一眼可复述的结构。
- Pattern：cta-box + four-field action rail
- Density：1 个主张 + 4 个支撑块 + 1 条边界/来源；超出下沉，不缩字号。
- Content：现场：指定一位平安窗口并确认是否安排诊断；会后 5 个工作日内：确认参会人与时间，不要求必须召开；第一交付物：一页《场景诊断结论》；只有值得继续，才形成验证章程
- Evidence：input/outline/04-next-step-p26-p28.md#P27
- Assets needed：无新增资产；使用 framework 结构原语
- Boundary：不是采购会、立项会或试点启动会。

### P28 · org-ai-collaboration-close

- Q0：结论页
- Q1：业务 AI 领先之后，让人、知识、流程与智能体跨越组织接缝。
- Q2 A：唯一主张/主结构｜字号 48–56px（证据数字可 72px）｜容器 页面一级 hero｜装饰 ceremonial closing hero 的主连线/主轴，最多一处克制渐变｜对齐 左或沿主轴｜字距 -0.02em｜字重 800
- Q2 B：2–4 个关键模块｜字号 28–32px｜容器 二级卡/轨道/层级｜装饰 1px 品牌色边框或色条｜对齐 左｜字距 -0.01em｜字重 700
- Q2 C：解释、证据、开放问题｜字号 20–24px｜容器 三级浅色 zone/窄带｜装饰 hairline/小标签｜对齐 左｜字距 normal｜字重 500
- Q2 D：来源、口径、模拟/权限边界｜字号 16–18px｜容器 底部注脚带｜装饰 无或单色提示点｜对齐 左｜字距 0.01em｜字重 500
- Q3：黑白框架先验证 ceremonial closing hero 的主次、留白与 1/3 眯眼焦点；不以缩字号换容量。
- Q4：深海军蓝底；飞书蓝/青/紫用于结构，平安红仅作风险与共品牌点缀；无 emoji、无伪造 Logo、无真实阴影
- Design intent：P28 是结论页，唯一重点是“业务 AI 领先之后，让人、知识、流程与智能体跨越组织接缝。”；以 ceremonial closing hero 形成一眼可复述的结构。
- Pattern：ceremonial closing hero
- Density：1 个主张 + 2 个支撑块 + 1 条边界/来源；超出下沉，不缩字号。
- Content：连接人、知识、流程与智能体的组织 AI 协同底座；从一个真实问题开始
- Evidence：input/outline/04-next-step-p26-p28.md#P28
- Assets needed：framework:lark-logo.png；framework:lark-cover-bg.jpg；framework:lark-slogan.png；缺口：共享客户 Logo 池未发现中国平安官方 Logo；不得生成仿制标识
- Boundary：不新增方案信息；现场已进入讨论时只作为结束屏。

### B1 · minimum-validation-scope

- Q0：方法论页
- Q1：只有客户已点名真实项目时，才把现场输入转成候选评估与最小验证范围。
- Q2 A：唯一主张/主结构｜字号 48–56px（证据数字可 72px）｜容器 页面一级 hero｜装饰 decision matrix + minimum-scope hero 的主连线/主轴，最多一处克制渐变｜对齐 左或沿主轴｜字距 -0.02em｜字重 800
- Q2 B：2–4 个关键模块｜字号 28–32px｜容器 二级卡/轨道/层级｜装饰 1px 品牌色边框或色条｜对齐 左｜字距 -0.01em｜字重 700
- Q2 C：解释、证据、开放问题｜字号 20–24px｜容器 三级浅色 zone/窄带｜装饰 hairline/小标签｜对齐 左｜字距 normal｜字重 500
- Q2 D：来源、口径、模拟/权限边界｜字号 16–18px｜容器 底部注脚带｜装饰 无或单色提示点｜对齐 左｜字距 0.01em｜字重 500
- Q3：黑白框架先验证 decision matrix + minimum-scope hero 的主次、留白与 1/3 眯眼焦点；不以缩字号换容量。
- Q4：深海军蓝底；飞书蓝/青/紫用于结构，平安红仅作风险与共品牌点缀；无 emoji、无伪造 Logo、无真实阴影
- Design intent：B1 是方法论页，唯一重点是“只有客户已点名真实项目时，才把现场输入转成候选评估与最小验证范围。”；以 decision matrix + minimum-scope hero 形成一眼可复述的结构。
- Pattern：decision matrix + minimum-scope hero
- Density：1 个主张 + 4 个支撑块 + 1 条边界/来源；超出下沉，不缩字号。
- Content：候选方向矩阵由现场输入重新排序；一个真实项目；一个工作空间；一个 AI PM；一个结果账本
- Evidence：input/outline/05-appendix-b01-b02.md#B1
- Assets needed：input/outline/assets/reference/b01-project-war-room.png
- Boundary：无客户输入不展示推荐；只在客户主动进入执行讨论时展开。

### B2 · eight-week-reference-framework

- Q0：方法论页
- Q1：8 周只是双方形成场景共识后的参考框架，且必须同时定义继续、校正与停止。
- Q2 A：唯一主张/主结构｜字号 48–56px（证据数字可 72px）｜容器 页面一级 hero｜装饰 I 5-step timeline + B verdict cards 的主连线/主轴，最多一处克制渐变｜对齐 左或沿主轴｜字距 -0.02em｜字重 800
- Q2 B：2–4 个关键模块｜字号 28–32px｜容器 二级卡/轨道/层级｜装饰 1px 品牌色边框或色条｜对齐 左｜字距 -0.01em｜字重 700
- Q2 C：解释、证据、开放问题｜字号 20–24px｜容器 三级浅色 zone/窄带｜装饰 hairline/小标签｜对齐 左｜字距 normal｜字重 500
- Q2 D：来源、口径、模拟/权限边界｜字号 16–18px｜容器 底部注脚带｜装饰 无或单色提示点｜对齐 左｜字距 0.01em｜字重 500
- Q3：黑白框架先验证 I 5-step timeline + B verdict cards 的主次、留白与 1/3 眯眼焦点；不以缩字号换容量。
- Q4：深海军蓝底；飞书蓝/青/紫用于结构，平安红仅作风险与共品牌点缀；无 emoji、无伪造 Logo、无真实阴影
- Design intent：B2 是方法论页，唯一重点是“8 周只是双方形成场景共识后的参考框架，且必须同时定义继续、校正与停止。”；以 I 5-step timeline + B verdict cards 形成一眼可复述的结构。
- Pattern：I 5-step timeline + B verdict cards
- Density：1 个主张 + 4 个支撑块 + 1 条边界/来源；超出下沉，不缩字号。
- Content：W1 场景与基线；W2 安全与配置；W3–4 影子运行；W5–7 真实运行；W8 复盘决策；退出：继续/校正/停止
- Evidence：input/outline/05-appendix-b01-b02.md#B2
- Assets needed：无新增资产；使用 framework 结构原语
- Boundary：不属于主汇报；目标值必须在真实基线后共同确定。

## Renderer handoff priorities

1. 先落五个 iframe 页的离线固定路径和静态降级图，再完成 raw 页面。
2. P5/P9/P10/P14 先检查 evidence gate；未通过即降级，不等待全 deck。
3. P12/P19/P24 的边界文字必须在 1440×810 下常驻可见。
4. P9 为可跳过页；主讲彩排以 34 分钟为上限。
5. P1/P28 若无中国平安官方 Logo，使用纯文字共品牌，不生成仿制标识。
