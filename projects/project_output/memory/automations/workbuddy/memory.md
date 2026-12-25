# WorkBuddy 双周自省 - 执行记录

> 路径说明（第 15 期起）：本文件为任务指令指定的规范路径 `G:\project_output\.workbuddy\memory\automations\workbuddy\memory.md`。
> 第 1~14 期的历史记录仍在旧路径 `G:\project_output\.workbuddy\automations\workbuddy\memory.md`（sync.ps1 不同步该目录）。
> 两处并存属路径漂移遗留问题，建议后续合并（见 2026-10-29 报告发现 7）。

## 2026-12-24 18:00（第19次）

- 状态：✅ 报告生成完成
- 报告路径：`G:\project_output\self-reflect\2026-12-24.md`
- 覆盖窗口：2026-12-10~12-24；发现数 **9 条（高优 3、中优 3、低优 3）**；健康度 **6.5/10**（↑ from 6.3）
- **本期最重要：成本大幅回落但规则层第 3 期零更新**。总 credits 21,399→7,091（−67%）、TOP1 15,355→2,987（−81%）、交互占比 97.3%→90.6%，上期"单会话失控"解除；但成本形态变为**企微在线幻灯片整页重建循环**（54% credits，12/22 第8页重建 ≥8 次，根因是 `wecom-cli slide` 无形状级编辑 + `page get` 不返回图片源）。`SKILL.md`/`quality-gates.md` mtime 仍 11-13（41 天），experience.md 55→64KB、去重库 138→173KB/734 条（第 4 期增长）
- 三条高优：①建 `wecom-slide-page-kit` 或在 quality-gates 加「在线幻灯片」专项门禁（线上相邻页实测样式 + 用户手贴图后禁整页重建 + JSX 铁律）；②quality-gates 加 ≤10 行「口径与边界」检查组 + SKILL.md 自返工改 4 个独立判断 + 4 周规则提升回路（内容边界纠正第 2 期蝉联，行业支撑 Olson 12-12 实验 / vibe-workflow 12-13 重构 / 微软亚研杨一帆 AICon）；③明确 `C:\Users\kaienyang\.codex\AGENTS.md` 为单一源同步 USER.md / 重写 MEMORY.md + 去重库分片纳入 sync + experience.md 两层
- 系统层：50 成功 0 失败（另 1 次本次自省进行中），三条线 14/14 零断档，连续第 4 期满分；全盘扫描 18 份 daily memory（workclaw 9 + others 5 + github-trending 4）
- 配置时效第 9 期停滞（USER.md 95 天、SOUL.md 85 天、MEMORY.md 118 天），但 12/17 新建 10.8KB `AGENTS.md` 属绕道部分落地；PENDING_REVIEW 积压至 5 份
- 学习闭环 W50–W52 三周报逐字节等长 1008B、pattern 3/3 deprecated；archive/tasks 空置 239 天
- 行业信号：Olson 42 题强流程反噬、vibe-workflow 78→35 行、CoALA 记忆四类分家、Don't Break the Cache、Claude Code /skill-doctor、Agentic AI Summit 上海 12-18
- [PENDING_REVIEW] 报告待用户审阅

## 2026-12-10 18:00（第18次）

- 状态：✅ 报告生成完成
- 报告路径：`G:\project_output\self-reflect\2026-12-10.md`
- 覆盖窗口：2026-11-27~12-10；发现数 **10 条（高优 3、中优 4、低优 3）**；健康度 **6.3/10**（↓ from 6.9）
- **本期最重要：规则层僵住、案例层膨胀**。上期三条高优建议配置改动 **0/3**（SKILL.md/quality-gates.md mtime 仍 11-13），去重库 102→138KB（第3期恶化）、experience.md 22→55KB（×2.5）；同期用户纠正主战场从"数字口径"迁移到"内容边界"（发明词/自造结构/擅自分层/统计型整理，至少6次），现有门禁零覆盖
- 三条高优：①闭环粒度分级 + 视觉方向2轮规则（TOP1 单会话 15,355 credits 创新高，12-09 同一 HTML 改12轮）；②quality-gates 加"内容边界四问"并与"参照系四问"合并（把 8/28 教训 + 本期6次纠正泛化）；③双资产分层/分片 + 建立4周一次的规则提升回路（本期检索 Self-Context / HarnessMM / 结构化记忆协议支撑）
- 系统层：50 次运行 **0 失败**，三条线 14/14 零断档，连续第3期满分；全盘扫描机制持续生效（13 份 memory / 8 工作区）
- 成本口径修正：TOP1 会话创建于 11-26（跨窗），"总成本降6%"含边界效应；剔除 TOP1 后本期仅 6,044 credits（上期 14,773）——问题从"普遍过度执行"收敛为"单会话失控"
- 学习闭环 W50：pattern 库 3/3 全部 deprecated、活跃0候选0，统计层正式清空；PENDING_REVIEW 积压至 4 份，建议摘要减到3条
- 策略结论延续：规则进 skill 有效（本期经验库新增18条，用户直接说"走 full-cycle-workflow"），但缺"经验→规则"提升回路导致规则层 27 天零更新
- 配置时效第8期停滞（USER.md/BOOTSTRAP 81天、MEMORY.md 104天）；自省 prompt 仍 721 字符
- [PENDING_REVIEW] 报告待用户审阅

## 2026-11-26 18:00（第17次）

- 状态：✅ 报告生成完成
- 报告路径：`G:\project_output\self-reflect\2026-11-26.md`
- 覆盖窗口：2026-11-13~11-26；发现数 **9 条（高优 3、中优 4、低优 2）**；健康度 **6.9/10**（↓ from 7.4）
- **本期最重要：机制落地与成本失控同时发生**。上期反复建议的规则层改造，用户没有改配置、而是 11/13 新建 `full-cycle-workflow` skill 把"全量证据→闭环验收→确认才沉淀"编码成流程并高频使用→**死锁被"建 skill"绕过**（约 5 条建议行为式落地）。代价：交互式 credits 占比 88%→**97%**（22,029），单会话最高 **7,954 credits**（陪玩语料，占全期 35%），同一份效果评估 HTML 被打磨 8–10 轮、每轮全量核验→**五段闭环在深度任务上过度执行**
- 三条高优：①闭环粒度分级+checkpoint（成本）；②口径错误升级为"参照系/因果"层（89.9%共现≠响应、闲聊vs战术分母错、未触发基线缺失、正净差≠绝对增加），quality-gates 只覆盖表层数字；③双资产膨胀——去重库 102KB/457 条仍无备份（第2期反向恶化）+ experience.md 22KB 混入一次性细节
- 系统层：49 次运行 **0 失败**，三条线 14/14 零断档；全盘扫描机制本期生效（12 份 memory，未再误判"产出下降"）
- 策略结论：**"规则要生效优先写进高频 skill/长期记忆，不依赖改自动化 prompt"**——上期"改 prompt 解锁死锁"优先级下调
- 配置时效第 7 期停滞（BOOTSTRAP 67 天 / USER.md 67 天 / MEMORY.md 90 天）；自省 prompt 仍 721 字符
- [PENDING_REVIEW] 报告待用户审阅

## 2026-11-12 18:00（第16次）

- 状态：✅ 报告生成完成
- 报告路径：`G:\project_output\self-reflect\2026-11-12.md`
- 发现数：**12 条（高优 4、中优 5、低优 3）**；上期执行率 **0/10**（唯一"落地"项为行为漂移）；执行率曲线 20%→8%→0%
- **本期最重要：推翻上期结论**。上期"产出下降"判断源于**观测窗口错位**——自省在 `G:\project_output` 运行，只读该目录 memory（10/30 起 0 份），而 88% 的算力与全部实质工作在 `gpt_test`/`workclaw`/`others`。机制修订：**"没有记录"必须区分「没发生」与「记在别处」**，判断"活动为 0"前先做全盘 `*.workbuddy/memory` mtime 扫描
- 系统层：54 次运行 **0 失败**（100%），三条产出线零断档，推送连续 23 天 `errcode=0`；日报单次成本 40.7→31.3 credits（-23%，社区源事实上停采的副产品）
- 成本结构首次拆分归属：总 5,634 credits = automation 655（12%）+ interactive 4,979（88%）；top1 单会话 2,573 credits（陪玩语料，gpt-6.1-sol）占全期 46%
- 四条高优：①自省观测窗口错位（cwd + 读取路径）；②去重库 38.9→70.6KB（+81%），单次注入约 19.8k tokens，落入 StateBench「10K–64K 状态追踪退化区」，且全库唯一无备份；③"全量→归纳→改写→确认→才沉淀 skill"两次被显式纠正未成规则；④口径混用 2 天 4 次（不同复现规则/单位/样本边界被混用）
- 中优五条：自省 prompt 三期未更新导致死锁（缺"上期跟踪"步骤）、技能元数据税（121 技能 / 34,737 字符 / 287 字符每技能，约基准 9 倍；9 个重叠设计技能 + 4 个来源不明 skill_2053*）、学习闭环统计层已死但人工沉淀健康、配置时效第 6 期停滞（MEMORY.md 自相矛盾）、USER.md 需 5 处更新
- 健康度：**7.4/10**（上期 7.6 含错误结论加成，本期按修正后重算）
- **若只做三件事**：改自省 prompt 读取路径+加上期跟踪；去重库分片+纳入 sync；SOUL 加两条硬规则
- [PENDING_REVIEW] 报告待用户审阅

## 2026-10-29 18:00（第15次）

- 状态：✅ 报告生成完成
- 报告路径：`G:\project_output\self-reflect\2026-10-29.md`
- 发现数：**10 条（高优 3、中优 5、低优 2）**；上期执行率 **8%**（1/12，↓ from 20%）
- 关键变化：
  - 🟢 **系统层全面翻正**：10/15~10/29 共 56 次运行，成功 53、失败 2（均在 10/15 上午，`-32603 / Internal error`）→ **成功率 96.4%**（上期失败率 62%）。三条产出线零断档：ai_daily 15 天、km 16 天、trending 18 天。日报推送 10/21 起连续 9 天 `errcode=0`
  - 🔴 **推翻上期处方（本期最重要）**：失败率归零**未做任何 harness 改动** → 上期"根因=平台 524"判断正确，但"加重试 + 落盘自检"开错。真正有效的是用户 10/20 自建 `wecom_bot_push.py` 把"需审批的 A2A"换成"免审批的机器人直连"。**机制修订：换依赖 > 加补偿**
  - 🔴 **诊断字段第二次踩坑**：上期把 5 个已 `deleted_at` 的任务误判为"僵尸 ACTIVE"（`ai`/`ai-2` 6/11、`km-ai-2` 7/1、`automation-2` 8/11、`automation-1784084795294` **10/16**）→ **读表三问**（软删除 / 内层错误 / 状态修饰字段）
  - 🟢 **成本首次可量化**（`session_usage` join `metadata_json.sessionId`；旧 `usage.byCategory` 已失效）：两周 877.7 credits / 507 万 tokens，`f216f548` 独占 **70%**（38.1 credits/次、150k tokens/次）
  - 🟢 **去重库成线性成本项**：`dedup_history.json` 38.9KB / 182 条 / ≈10.9k tokens 每次读入（占单次 7.3%），日均 +600 tokens，**无分片/无归档/无备份**
  - 🟢 **社区源连续 7 天零产出**（约 95 次检索净产出 0 条），却仍占 prompt 47% 的信源预算 → 建议降级为每周 2 次抽样
  - 🟢 **信源可信度教训 5 天 4 次**（壹语前研 / AI OPC 社区 / llmgateway / 虎扑帖）从未沉淀 → 建议插入分级 + "发布日期以厂商官方日志为准"硬规则
  - 🟡 **63 个 skill 全量元数据加载**（≈6.3k tokens/次）、4 个 `skill_2053*` 来源不明目录（第 6 期）、Snyk 36.82% 缺陷率
  - 🟡 **学习闭环事实死亡**：0 active pattern、candidate use_count=0、2 条 episode 停在 9/3、周报 W41~W44 逐字节等长 1038B、剪枝预检误报"状态良好"（实际 2/3 deprecated）
  - 🟡 **自省 prompt 从未更新**（721 字符原文，仍写"只出报告"）→ A1-4/A1-5 死锁：改 prompt 的建议卡在没人改 prompt
  - 🟡 **凭证边界错位**：`wecom_bot_config.json`（bot secret 明文）在 `ai_daily_report/`，sync.ps1 只同步 memory/learning/scripts 故 **secret 未泄露（全库扫描 0 命中）**；但 chatid 已随 memory 进公开 GitHub（1 处，低危）
  - 🔵 **记忆保护**：`archive/` 仍空（168 天）、32 个 daily memory（最早 4/30，182 天）、钉住机制不存在、`tasks/` 空
  - 🟡 **10/23~10/29 无交互式工作日志**（7 天），但同期 `f216f548` 执行记录每日更新 → 记录能力正常，是**写错了地方**；建议 daily memory 只记"人做的决策与产出"
  - 🟢 **行业信号**：10/22 Anthropic 将 Agent Skills 捐给 **AAIF（Linux Foundation）**；10/23 MCP TS SDK 2.4.0 落地 **SEP-2640（Skills over MCP，skills/list + per-file SHA-256）**；渐进披露 ~100 tokens/skill 元数据、body <5k；Cloudflare Code Mode 把 2,594 工具 117 万 tokens 压到约 1,000；Snyk 扫描 3,984 skill，36.82% 有缺陷、13.4% 含 CRITICAL
- 健康度：**7.6/10**（↑ from 7.0）—— 可靠性 9、推送 9；配置时效性 3、学习闭环 2
- 本期用户工作：地铁逃生·专属 AI 队友收益风险分析（10/16，多轮口径纠偏）、日报推送通道方案 C 改造（10/20，逆向长连接协议）、学习闭环自省（10/19 W43、10/26 W44）
- [PENDING_REVIEW] 报告待用户审阅
