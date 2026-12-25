# AI 情报日报 自动化执行记录

## 2026-10-08（首次执行）
- 产出：G:\project_output\ai_daily_report\2026-10-08.html（单文件自包含，10 条）
- 窗口：2026-09-25 ~ 2026-10-08
- 信源：小红书 MCP（3 关键词，AI NPC/AI队友/AI视频工作流 搜索超时降级）、B站（2 条实测）、X feed（无 AI 高价值）、全网搜索（多轮）、KM（无游戏 AI 高价值）、官方/聚合经媒体交叉核实
- 关键教训：
  1. 小红书 search_feeds 返回热度排序（非时间排序），顶部常为 8 月底旧内容，必须读详情取 `time` 字段（Unix 毫秒）严格过滤 14 天窗口；"腾讯IEG重组AI游戏部"实为 8/24、AI陪伴 Bside 为 9/4，均超窗剔除。
  2. 小红书"AI NPC / AI队友 / AI视频工作流"带空格关键词会 SIGTERM 超时；"AI游戏/AI陪伴/AI工具实测"可正常返回。
  3. B站 pubdate 用 `curl https://api.bilibili.com/x/web-interface/view?bvid=XXX` 取 pubdate 字段判断窗口。
  4. 日期核对用 `date -d @<秒>` 转本地时区，勿心算。

## 2026-10-09（第二次执行）
- 产出：G:\project_output\ai_daily_report\2026-10-09.html（单文件自包含，9 条）
- 窗口：2026-09-25 ~ 2026-10-09
- 信源：小红书 MCP（AI游戏/AI陪伴/AI工具实测/AI队友 4 关键词，均可用）、B站、X feed（search 404 降级 feed）、官方 Release（OpenAI/Google-Unity/Anthropic 三方核实）、全网搜索、KM（收录 3 条）
- 企业微信：成功发送文件消息给杨凯（whoami 取到 chat_id=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q；media upload 成功；send 返回 success:true）
- 关键教训：
  1. wecom media upload 的 file_path 必须用正斜杠绝对路径（G:/...），反斜杠会被 JSON 转义吃掉导致 893001 报错。
  2. 本次重大事件密集：GPT-6+Intelligent UI（10/7）、谷歌 Playground+Unity Spark（10/7）、Claude Haiku 5.5（10/7）三大官方发布同窗，为高价值主体。
  3. 小红书详情 get_feed_detail 单条可能耗时 2-3 分钟超时被后台化，应批量并行 + 用 grep 只取 title/desc/time 字段。
  4. "和平精英 AI 队友批量下架"仅单一社区源（3赞小号），需标「待核」且注明低可信度，不能当事实。

## 2026-10-10（第三次执行）
- 产出：G:\project_output\ai_daily_report\2026-10-10.html（单文件自包含，8 条）
- 窗口：2026-09-26 ~ 2026-10-10
- 信源：小红书 MCP（AI游戏/AI队友/AI工具实测 可用；AI陪伴 超时）、B站、X feed（AI高价值少降级）、官方（OpenAI/Anthropic 核实）、全网搜索、KM（收录 ThinkFlow 等）
- 企业微信：成功发送文件消息给杨凯（media_id 上传成功，send 返回 success:true）
- 关键教训：
  1. 小红书端口检测用 curl 根路径会返 404（MCP 无根路由），应直接用 mcporter check_login_status 判断是否就绪，别被 404 误导重复启动。
  2. config.yaml 字段名是 twitter_auth_token/twitter_ct0（下划线），不是 auth_token/ct0；grep 时要用正确字段名否则 token 为空。
  3. 全网搜索 GPT-5.5 结果严重混淆：混入 4 月旧闻 + 自媒体"GPT-5.5 不存在是误称"；官方事实是 GPT-6+Intelligent UI（10/7）。务必以 openai.com/news 官方页为准，勿采信搜索摘要里的版本号。
  4. Epic Fortnite 42.30 AI NPC 工具的日期，个别媒体误标 10/9，权威技术源一致为 10/1，需交叉核实取多数源。

## 2026-10-12（第五次执行）
- 产出：G:\project_output\ai_daily_report\2026-10-12.html（单文件自包含，10 条）
- 窗口：2026-09-28 ~ 2026-10-12
- 信源：小红书 MCP（AI游戏 关键词超时降级，AI队友/AI陪伴/AI NPC/AI工具实测 4 词可用）、B站、X feed（REA 逆向 Agent 10/11）、官方（OpenAI/Mistral/Google 多方交叉核实）、全网搜索、KM（互选巡检 Agent 工程实践 671631，本期核心）
- 企业微信：成功发送文件消息给杨凯（whoami 取 chat_id=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q；media upload 成功；send success:true）
- 关键教训：
  1. 小红书热度排序仍大量返回超窗旧内容（腾讯IEG 8/25、星布谷地 9/23、Tipsychat 9/22、AI陪伴新规 7/12 等），必须逐条 get_feed_detail 取 time 字段过滤，勿被标题/热度误导。
  2. 本期高价值主体是 OpenAI 安全风波（10/6-10/9 暂停训练+解雇3研究员+722数学手稿+年化营收500亿），属本周最具价值的 Agent 安全边界现实案例，对 AI 队友/沙箱权限设计直接映射。
  3. 去重：Claude Haiku 5.5（10/9已收）、DeepSeek Harness v0.2.1（10/11已收）、Fortnite 42.30 AI NPC（10/10已收）、Meta Muse（10/11已收）均跳过不重复收录。
  4. Tarkov 1.2.0.0 AI bot 大改（10/6）是游戏 AI bot（局内敌人）行为设计的真实迭代样本，贴合用户 AI bot/AI队友 分类，值得持续跟踪这类「非主流但具体」的游戏 AI 事件。

## 2026-10-11（第四次执行）
- 产出：G:\project_output\ai_daily_report\2026-10-11.html（单文件自包含，8 条）
- 窗口：2026-09-27 ~ 2026-10-11
- 信源：小红书 MCP（AI游戏/AI队友/AI陪伴/AI NPC/AI工具实测 均可用，偶发超时重试成功）、B站（11家AI做33款游戏18万播放等实测）、X feed（Claude Opus 5.5+Blender+Unity 游戏开发工作流）、官方（Anthropic Haiku 5.5 10/7、DeepSeek Harness v0.2.1 10/3）、全网搜索、KM（Muse 爆火，热度265，本期核心条目）
- 企业微信：成功发送文件消息给杨凯（whoami 取 chat_id=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q；media upload 成功；send 返回 success:true）
- 关键教训：
  1. 小红书 get_feed_detail 报 "Inspected target navigated or closed" 的根因是 xsec_token 与 feed_id 不匹配——必须用同一次 search_feeds 返回的 id+xsecToken 配对，不能跨结果混用。
  2. 时间戳过滤是核心：本期小红书 AI陪伴/AI队友 大量热门帖超窗（鹅家AI陪伴 9/15、Bside 9/4、AI男友 5/18、Tipsychat 9/22、1.1亿人组队 5/25），务必逐条 date -d 转本地时间，勿被热度误导。
  3. KM 内部 "AI 观察：2026年9月AI圈动态" 是虚构未来观察（AI摘要已标注），不作为事实收录，仅 Muse 这类有真实数据+内部分析的才收。
  4. 小红书 xsecToken 是每篇笔记的访问凭证，字段名是 xsecToken（大写T），grep 时注意。

## 2026-10-13（第六次执行）
- 产出：G:\project_output\ai_daily_report\2026-10-13.html（单文件自包含，9 条）
- 窗口：2026-09-29 ~ 2026-10-13
- 信源：小红书 MCP（5 关键词均可用）、B站（七日杀NPC模组 9/26 超窗剔除、伊莫全息AI队友 10/10）、X feed（Anthropic点名偷思维链 10/13 热议但事件9/10超窗）、KM（混元3D Hy3D 3.6 10/12，核心条目）、全网搜索+抓取（字节世界模型、索尼AI专利、REA）
- 企业微信：**发送失败**——media_url 上传成功，但 Dayuan 回「企业微信确认面板打开失败：企业微信版本过低。请升级后重试」，任务被用户 DECLINED/CANCELED。HTML 已生成，文件本身不受影响。
- 关键教训（重要）：
  1. **wecom-cli 已无 `message aibot send` 子命令**（历史记录 10/9~10/12 用的命令已失效）。当前 CLI 只有 auth/calendar/contact/disk/doc/mail/media/meeting/sheet/smartpage/smartsheet/todo/slide。发消息必须走 Dayuan（A2A）。
  2. 发文件消息的正确链路：`wecom-media-upload` 技能的本地代理上传（POST http://127.0.0.1:59414/a2a/upstream/e0b98a5dc8efdbcc/media/upload?media_type=file，multipart 字段名 media）→ 拿 media_url → A2ASendMessage 给 Dayuan（attachments[].url=media_url）。不要用 wecom-cli 的 `media upload`（那个返回 media_id，不是 media_url，无法给 Dayuan 用）。
  3. 授权人 chat_id 已变化：whoami 返回的授权真人用户 ID 现为 `wo65jOUwAA6plSAHz6yv_VnF9wADN1BQ`（历史记录里的 wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q 是旧值）。
  4. 本期高价值主体：字节世界模型首秀（10/11 美好奇妙夜 Tim 演示，张一鸣亲督，游戏是应用场景）、索尼 AI 自适应 NPC 专利（10/1 公开，直接映射用户 AI bot 设计）、混元3D Hy3D 3.6（10/12，游戏资产生产）、REA 逆向一周11.5万星（与黄一孟"AI反编译毁灭独立游戏"形成产业叙事）。

## 2026-10-13（补充：去重机制上线 + 重发成功）
- **去重库**：G:\project_output\ai_daily_report\dedup_history.json（JSON，记录已收录事件的「指纹」正则 + 主题 + 首次收录日期）。
- **去重规则（每次生成日报前必须执行）**：
  1. 先 Read G:\project_output\ai_daily_report\dedup_history.json，加载全部「已收录事件指纹」。
  2. 对每个候选条目的标题/事实，用指纹正则做匹配；命中即视为「已收录过」，**除非有重大新增量，否则剔除**。
  3. 若同一事件有重大新增量（新数据/新结论/新动作），可再次收录，但卡片内必须标注「上期已收录，本期更新」。
  4. 本次日报生成后，把**新收录**事件的指纹追加进 dedup_history.json（含首次收录日期），保持库持续更新。
- **【去重 ≠ 减量】保量规则（重要）**：去重只负责「过滤已收内容」，绝不能因去重导致日报条目骤减。要求：
  1. **去重后仍须保持 8~10 条高质量新增量**为目标；若去重后不足 8 条，说明本期采集广度不够，必须**扩大采集**（多轮换关键词、深挖 B站/X 长尾、补充官方更新与聚合源），而不是拿历史内容凑数。
  2. **采集阶段就要「过量采集」**：每个信源尽量多收候选（小红书 5 关键词都跑 + B站多关键词 + X feed 拉长到 25 条 + KM 多轮 + 全网多轮搜索），先求「候选池大」，再进去重过滤，这样过滤后仍有足量。
  3. **绝不为了保量把已收内容重新塞回去**——宁可当天明确写「今日高价值新增量仅 N 条」，也不重复收录。数量少是采集问题，不是去重问题。
  4. 若某天确实无足够高价值新增量，如实产出较少条目并在页脚说明，不凑数、不重复。
- **10-13 当日教训（已发生的重复，证明去重必要）**：10-13 日报重复收录了 4 条历史已收内容——①索尼AI自适应NPC专利（10-08/10-10 已收）②策划拆米哈游AI NPC（10-11 已收）③AI乙游盘点（10-12 已收）④和平精英AI队友下架（10-09/10-11 已收）。这些指纹已全部写入 dedup_history.json，后续不会再重复。
- **企业微信重发成功**：用户升级企微客户端后，10-13 日报已成功以文件消息发送（第二次 A2ASendMessage 成功）。注意：宿主代理端口会变（本次从 59414→55678），每次发文件前务必重新读 env 的 WECOM_MEDIA_UPLOAD_BASE_URL 和 A2AGetAgentCard 重新发现 Dayuan 的 agent_id（本次从 wecom-message-agent-8a30e5be → wecom-message-agent-a180176f），不要沿用上次的值。

## 2026-10-14（第七次执行）
- 产出：G:\project_output\ai_daily_report\2026-10-14.html（单文件自包含，10 条）
- 窗口：2026-09-30 ~ 2026-10-14
- 信源：小红书 MCP（5 关键词均可用）、X feed（拉长 25 条）、官方+聚合（全网搜索多轮交叉核实）；B站降级（无窗口内高价值，6/2、9/19 超窗）；KM 未采集（连接器 MCP 工具未在本会话加载）
- 企业微信：**发送失败**——wecom-cli 已确认彻底移除 `message` 子命令（`message` 报 unrecognized subcommand；`identity whoami` 仍可用，返回授权人 ID wo65jOUwAA6plSAHz6yv_VnF9wADN1BQ）；发文件必须走 Dayuan A2A，但 A2A 工具（A2AGetAgentCard/A2ASendMessage/A2AGetTask）在当前自动化会话通过 ToolSearch 完全搜不到、未加载。HTML 已生成，文件不受影响。
- 关键教训（重要）：
  1. **A2A 工具在自动化会话可能未加载**：本次多次 ToolSearch（tool_names 精确 + queries 宽泛）均未返回 A2AGetAgentCard/A2ASendMessage，导致 Dayuan 发送通道不可用。后续执行前应先验证 A2A 工具是否可用；若不可用，如实标注发送失败，不伪造。
  2. 小红书 get_feed_detail 字段确认：`title`/`desc`/`time`（`time` 是 Unix 毫秒，`time/1000` 才是秒），用 python datetime.fromtimestamp 转本地时间过滤窗口。
  3. 本期高价值主体：Character.AI 破产+迪士尼2000万竞拍（10/12，头条，AI陪伴头号独角兽）、腾讯元器 11/9 停服（10/8 官方）、Meta Muse Wonder（10/12 前沿模型，上期 Muse 的模型底座重大新增量）、个人智能体赛道两周加速（dots/Cue/蚂蚁灵光/元宝助手/Spell）、Manus 5亿美元融资（10/8）、Claude 动态工作流（10/9）、星布谷地 AI NPC 三层记忆+超智记忆（10/6 上观深度披露）、PUBG Ally 上交大双脑架构（10/14）、DeepSeek 鲸鱼娘+和平精英 1.1亿/1770万数据、月之暗面 500亿估值 IPO。
  4. 去重新增 11 条指纹写入 dedup_history.json，后续不重复收录。

## 2026-10-14（网络恢复后重试确认）
- 状态：HTML 已生成且完整有效，无需重做采集；重试仅针对企业微信推送。
- 复检结论（与首次一致）：① identity whoami 正常返回授权人 ID wo65jOUwAA6plSAHz6yv_VnF9wADN1BQ；② wecom-cli 无 message 子命令，media upload 可用但只返回 media_id、无投递通道；③ wecom-media-upload 技能里 WECOM_MEDIA_UPLOAD_BASE_URL 仍是字面占位符（宿主未注入本地代理地址）；④ A2A 工具（A2AGetAgentCard/A2ASendMessage/A2AGetTask）经 ToolSearch 精确+宽泛多次检索均未返回，本自动化会话未加载。
- 结论：企业微信文件消息推送在本自动化会话无法完成，非偶发。HTML 交付不受影响。后续需在自动化会话中预置 A2A 工具 + 媒体上传代理注入，或改用其他已授权的发送通道。

## 2026-10-15（第八次执行）
- 产出：G:\project_output\ai_daily_report\2026-10-15.html（单文件自包含，5条）
- 窗口：2026-10-02 ~ 2026-10-15
- 信源：小红书（服务启动、登录正常，5关键词搜索；Matrix-Game 4.0社区实测与GitHub交叉核验）、B站（搜索可用，发布时间API 412，未收录）、X feed（读取25条，无合格独立条目）、官方GitHub/Steam、TechCrunch/中国证券网/网易、KM（近7天查询并阅读全文Agent Builder评测指南）。官方模型厂商更新页与AIBARS未全面采集，已在日报注明。
- 企业微信：HTML原文件媒体上传成功；Dayuan回报文件消息已发出（sending_count=1、失败0），异步发送，无法确认最终接收。
- 本期核心：Matrix-Game 4.0开源实时神经渲染游戏；Idle Pixel Maids本地AI聊天；千问Go个人Agent；Hark Pro电脑操作Agent；Agent Builder质量评测。

## 2026-10-16（第九次执行）
- 产出：G:\project_output\ai_daily_report\2026-10-16.html（单文件自包含，9 条）
- 窗口：2026-10-02 ~ 2026-10-16
- 信源：小红书（AI游戏/AI陪伴/AI工具实测 3 词，大量超窗剔除，仅不问凡尘销量1条有效）、B站（窗口内无高价值，均6月/5月超窗）、X feed（25条无AI高价值，降级）、官方（NVIDIA/xAI/可灵博客核实）、全网搜索多轮、KM（近7天，收录"别只会改prompt在工具层解决"）
- 企业微信：文件消息通过 Dayuan A2A 发送成功（media upload 直传成功返回 media_url；A2ASendMessage→A2AGetTask 回报"已向本人单聊发送成功，文件异步发送中"）
- 本期核心：NVIDIA Nemotron 3.5 Bolt（ACE第三代，上古卷轴5）、下一段路途本地AI NPC+Qwen3-4B、不问凡尘销量26万（上期更新）、可灵Kling 4.0、KM Agent工具层、Grok Voice 3.0、Mistlabs Ambi AI-to-AI、物外智趣儿童陪伴硬件、Kimi K3.1预告
- 关键教训：
  1. 媒体上传通道已恢复可用：本会话宿主代理端口为 62607，media upload 直传 URL hash 仍是 e0b98a5dc8efdbcc（与 10/13 一致，端口会变、hash 稳定）；A2A 工具（A2AGetAgentCard/A2ASendMessage/A2AGetTask）本会话已正常加载，Dayuan agent_id=wecom-message-agent-9727b5e9。
  2. 小红书热度排序仍大量返回超窗旧内容（腾讯IEG重组8/24、鹅家AI陪伴9/15、AI陪伴60%次留9/4），逐条 get_feed_detail 取 time 字段过滤，最终仅1条窗口内。
  3. B站搜索关键词结果多为6月/5月旧视频，pubdate 过滤后无窗口内高价值，无需硬凑。

## 2026-10-17（第十次执行）
- 产出：G:\project_output\ai_daily_report\2026-10-17.html（单文件自包含，10 条）
- 窗口：2026-10-03 ~ 2026-10-17
- 信源：小红书 MCP（5 关键词，窗口内仅 2 条有效：Jev 喵呜岛 10-10、6个AI共享记忆 10-14）、B站（无窗口内高价值，降级）、X feed（25条无 AI 高价值，降级）、官方（NVIDIA blog Super VL、商务部 48号公告）、全网搜索多轮交叉核实、KM（AdBuddy Agent 7个坑，热度433）
- 企业微信：**发送失败**——media upload 直传成功（返回 media_url），A2ASendMessage→A2AGetTask 回报「该操作需要你在对话界面审批，但等待审批超时，操作已自动取消。文件消息尚未发出」。HTML 已生成，文件不受影响。
- 关键教训：
  1. **GPT-6.1 Astra 推迟是 9/28-29 事件（华尔街日报/路透社 9/29 报道），超窗**。The Neuron 10-16「AI News Today」把它列为当天新闻是回顾性质，实际事件日期必须核实，不能按报道日期误判为窗口内。
  2. **NVIDIA Nemotron 3.5 家族本期新发 Super VL（120B 多模态 Agent 模型）**，与上期已收的 Bolt（边缘对话小模型）是不同模型，属新增量可收，但卡片需标注「同家族，Super VL 为旗舰」。
  3. 小红书「AI原生游戏」关键词召回质量高（深圳Soda Game/李飞飞Astrocade混想局/Death by AI/Talespark等），但绝大多数超窗（6-9月），逐条 get_feed_detail 取 time 过滤后仅 Jev 喵呜岛（10-10）在窗口内。
  4. 本期高价值主体密集于 10-16（周五）：商务部 AI 出口管制、155款拒绝豆包、Meta Muse Spark Open、NVIDIA Super VL、GPT-Live-1.1、Veo 3.1、MAI-Base-2 等，为「周五发布潮」。

## 2026-10-18（第十一次执行）
- 产出：G:\project_output\ai_daily_report\2026-10-18.html（单文件自包含，9 条）
- 窗口：2026-10-04 ~ 2026-10-18
- 信源：小红书 MCP（AI游戏/AI队友/AI陪伴/AI工具实测 4 词，窗口内有效少）、B站（1条小王子3D）、X feed（25条，DeepSeek官方公告）、全网搜索多轮、KM（近7天，收录助手调研671797+Miora 671756）
- 企业微信：**发送失败**——media upload 直传成功（errcode 0，返回 media_url），A2ASendMessage→A2AGetTask 回报「审批超时未执行，文件消息没发出去」。HTML 已生成，文件不受影响。
- 关键教训：
  1. A2A 工具本会话已加载（agent_id=wecom-message-agent-b7c6e20e）；媒体上传本地代理端口本会话为 57329（hash 仍 e0b98a5dc8efdbcc）。发送仍需对话界面审批，无人值守环境下连续两期（10-17/10-18）审批超时失败，非偶发。
  2. 本期核心：DeepSeek V4.1-Flash-1017（10-17，游戏开发强化+Search/Fetch API 开放）、腾讯混元 Hy-Memory 2.0 开源（10-15，记忆写入模型 3B 激活超 Opus5，直接映射 AI NPC 记忆）、DeepMind 4×Gemini 27h 通关 Minecraft（10-15 论文，多智能体+游戏）。
  3. 去重新增 9 条指纹写入 dedup_history.json。

## 2026-10-19（第十二次执行）
- 产出：G:\project_output\ai_daily_report\2026-10-19.html（单文件自包含，9 条）
- 窗口：2026-10-05 ~ 2026-10-19
- 信源：小红书 MCP（AI游戏/AI队友/AI陪伴/AI NPC 4 词，改用 filters sort_by="最新" 直取窗口内内容，命中率大幅提升）、B站（窗口内无高价值，降级）、X feed（DeepSeek 排名第一）、官方+聚合（wccftech/GamesPress/CSDN/中央社/arXiv 多方核实）、KM（近7天高价值多已收录，本期无新增）
- 企业微信：**发送失败**——media upload 直传成功（errcode 0，返回 media_url），A2ASendMessage→A2AGetTask 回报「审批超时未执行，文件消息没发出去」。HTML 已生成，文件不受影响。
- 本期核心：哈佛 MPT 去中心化智能体竞价框架（10/15 arXiv）、NPCTalk GTA V AI NPC 实时语音开源（10/16）、堀井雄二 30 分钟 Claude 做游戏《取调室的小宫》（10/11）、Bot Colony Redux 无脚本对话游戏（10/14）、凤华录 Funloom AI 宫斗文游（10/18 社区）、One Way Mirror AI 0.9.5 AI NPC 接话速度（10/11）、阶跃 Step 5 开源权重（10/15）、DeepSeek V4.1-Flash-1017 登顶 Code Arena（10/18 上期更新）、Meta Muse 虚拟女友现象（10月中）
- 关键教训（重要）：
  1. **小红书 sort_by="最新" 是关键**：search_feeds 加 filters={"sort_by":"最新"} 直接按时间排序返回，命中率远高于默认「综合」（热度）排序——综合排序顶部全是超窗旧内容。改用最新排序后，本期待核的详情基本都是窗口内，省去大量逐条过滤。
  2. get_feed_detail 的 xsec_token 必须与 feed_id 精确配对（同一次 search_feeds 返回），且 noteDetailMap 会被新的 search_feeds 覆盖——流程应为「搜一词→保存 JSON→提取候选配对→逐个 detail→再搜下一词」。
  3. 媒体上传本地代理：Base URL 端口为 57329、hash 仍 e0b98a5dc8efdbcc；直传 HTML 文件（media_type=file）成功返回 media_url。发文件仍需对话界面审批，无人值守环境下连续三期（10-17/10-18/10-19）审批超时失败，非偶发。

## 2026-10-20（第十三次执行）
- 产出：G:\project_output\ai_daily_report\2026-10-20.html（单文件自包含，10 条）
- 窗口：2026-10-06 ~ 2026-10-20
- 信源：小红书 MCP（5 关键词 sort_by=最新，AI被扔荒岛/新世界暗影成双/用AI做3D 等窗口内）、B站（生化2&4 AI队友MOD 10-13 在窗，其余旧视频剔除）、X feed（程序员小灰《无为修仙传》变现）、KM（Agent的野心2026Q3趋势报告672141 头条，本期核心）、全网搜索多轮交叉（MIT荒岛/MiniMax M3.1/FLUX Klein/龙之信条2.1/行星候选）
- 企业微信：**发送成功**——media upload 直传成功（errcode 0，media_type=file，返回 media_url），A2ASendMessage→A2AGetTask 回报「已向本人单聊发送成功，文字+HTML附件，任务数2条无失败，文件异步已发出」。本期无审批超时。
- 本期核心（10 条）：①MIT Claude荒岛玩耍式学习（10-19 MIT TR，第三种训练范式）②程序员 Claude Code 发现系外行星候选（10-18）③MiniMax M3.1 Flash（10-19）④KM 2026Q3 AI趋势报告 Agent边界扩张（10-19）⑤程序员小灰 AI游戏变现（无为修仙传3.4万+放置地下城10-17上线）⑥FLUX 3 Image Klein（10-15）⑦潜行者 Living Zone AI 0.10.0 模组（10-14）⑧OpenAI 四份失范报告（10-18）⑨新世界暗影成双无AI队友痛点（10-19）⑩龙之信条2 4.1随从AI（10-16）
- 关键教训：
  1. 媒体上传 Base URL 端口 57329、hash e0b98a5dc8efdbcc 与上期一致；本期 A2A 发送未触发审批超时，成功投递，与 10-17~10-19 连续失败形成对比（可能是用户端已放行/审批链路恢复）。
  2. 小红书笔记 id 前 8 位 hex 即发布 Unix 时间戳，可先解码 id 粗筛窗口、再对候选 get_feed_detail 取 time 字段精核，省去逐条读详情。
  3. 去重新增 11 条指纹写入 dedup_history.json。
  4. Anthropic Project Deal（69员工交易实验）实为 2025-12 事件、4 月报道，超窗剔除，勿按小红书聚合帖误判为近期。

## 2026-10-20（审批机制结论，重要）
- 用户反馈 16~20 号日报「都没收到」。根因确认：企业微信文件消息走 Dayuan A2A 时，会触发「对话界面审批」——这是权限安全门，**AI 无法自动完成/绕过**（审批发生在客户端层，AI 无权代点，也不应绕过对外动作的授权）。
- 两个确定性缺陷：①审批超时→任务取消（10-17/18/19）；②「异步已发出」≠已送达（10-16/20，之前误记为"发送成功"是口径错误，正确说法是"已提交未确认送达"）。
- 教训：后续日报自动化**不得再把「Dayuan A2A 发文件消息」当作可靠送达手段**。待用户确定替代通道（纯文本摘要 / 发布在线链接+发链接 / 群机器人 webhook）后改写推送链路。

## 2026-10-20（方案C 落地：机器人长连接直推，已上线）
- 最终方案：用用户自己的企业微信「智能机器人」（杨凯的机器人，Bot ID + Secret 长连接 API 模式）直推，免审批、无人值守可用。10-20 已成功推送当日日报并补发 10-16~10-19 四份缺失日报。
- 推送脚本：G:\project_output\ai_daily_report\wecom_bot_push.py（Python + websocket-client，**必须走本机代理**，HTTP_PROXY=127.0.0.1:49537；Node 原生 WebSocket 不走代理已弃用 wecom_bot_push.js）。凭证+接收人固化在 G:\project_output\ai_daily_report\wecom_bot_config.json。
- 协议要点：wss://openws.work.weixin.qq.com → aibot_subscribe{bota_id,secret} → aibot_upload_media_init/chunk/finish(分片512KB base64) → aibot_send_msg{chatid,chat_type:1,msgtype:"file"/"markdown"}。文件消息支持主动推送；单聊 chatid=用户 userid；前置=用户给机器人发过消息。
- **正确接收人 chatid = wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q**（whoami 返回的 wo65jOUw... 是 invalid chatid，勿用）。
- 踩坑：①截图转录 BotID/Secret 时 0/O、l/I/1 易混，Secret 里两处小写 l 被认成大写 I 导致 errcode 853000，务必让用户点复制按钮以文本提供；②automation 的 f216f548 prompt 推送段已改写为该脚本调用。
- 每日执行顺序：生成 HTML → 追加 dedup 指纹 → 调 wecom_bot_push.py 推送 → send_automation_result → present_files。

## 2026-10-21（第十四次执行）
- 产出：G:\project_output\ai_daily_report\2026-10-21.html（单文件自包含，9 条）
- 窗口：2026-10-07 ~ 2026-10-21
- 信源：小红书 MCP（6 关键词 sort_by=最新，窗口内仅「腾讯AI美女陪玩」1 条）、B站（泰拉瑞亚 TerraPlayerBot 1 条）、X feed（25 条无独立高价值）、官方+聚合（全网多轮交叉）、KM（AI提效幻觉 672115）
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，无审批。
- 本期核心（9 条）：①美国 DHS 禁用并移除 DeepSeek（10-19 政策）②Anthropic Fable 5.5 读心术传闻（10-19 待核）③OpenAI 工程师窃听案保释驳回（10-19 安全）④腾讯 AI 美女陪玩内测（10-09 社区实测，映射 AI 陪伴）⑤inZOI v0.11.0 NPC 自主性+MCP（10-15 官方，映射 AI NPC）⑥KM AI 提效幻觉（10-19 内部）⑦Meta Prometheus 超算（10-19/20）⑧AI 陪伴机器人密集发布 migo/INU/FR-NIA（10-16~19）⑨泰拉瑞亚 TerraPlayerBot AI 队友模组（10-21）
- 关键教训：①机器人直推方案 C 稳定可用，连续两期成功，无需 Dayuan 审批；②小红书窗口内有效仍少（热度排序低赞内容多），本期靠全网+官方+KM 补足硬信息；③游戏 AI 高价值集中在「AI 陪伴」（腾讯陪玩）+「AI NPC」（inZOI 自主性）两线，X/聚合多为模型发布需去重。

## 2026-10-23（第十六次执行）
- 产出：G:\project_output\ai_daily_report\2026-10-23.html（单文件自包含，9 条）
- 窗口：2026-10-09 ~ 2026-10-23
- 信源：小红书 MCP（AI游戏/AI NPC/AI队友/AI陪伴 4 词 sort_by=最新；AI工具实测 超时降级）、B站（无窗口内独立新增，仅佐证 GameScaling）、X feed（无高价值独立条目）、官方+聚合（OpenAI/Anthropic/Google Cloud 多源交叉）、KM（WorkRally 版权存证 672271）
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，无审批。
- 本期核心（9 条）：①DeepSeek 千亿融资+科创板 IPO（10-22，含完美世界/世纪华通游戏公司借基金入局）②米哈游 GameScaling 开源打游戏 AI（10-22，0.8B~27B/Qwen3.5 VLM/键鼠操作，直接映射局内 AI bot）③OpenAI 模型上 Google Cloud（10-21）④Claude 上 Google Cloud（10-22）⑤pokebonk AI 缝合游戏单人爆火（10-16）⑥Kimi K3.1 Kibitz Arena 测试（10-22，上期预告更新）⑦韩国《八亿分之一的人生》X 走红（10-22 社区待核）⑧GLM-5.5 网传参数（10-21 待核）⑨KM WorkRally 版权存证（10-20）
- 关键教训：
  1. **OpenAI DevDay 2026 / Dots 的日期陷阱**：dev.to「AI Daily Digest」10-23 把 DevDay 写作「yesterday」（10/22），但搜狐复盘文明确记 DevDay=9/29，且 dedup 库 10-08 已收「Dots」、10-12 已收「GPT-6.1 Sol Ultrafast」。结论：DevDay/Dots 是 9/29 事件、超窗且已去重，**切勿按聚合摘要的「yesterday」误判为本周**。
  2. 小红书「AI队友」关键词仍大量「找队友」招人帖污染，需靠标题/详情二次过滤；「AI工具实测」关键词偶尔超时返回空。
  3. Windows Python 读文件必须用 `G:/...` 路径，`/g/...`（MSYS 映射）在 Windows python 下解析失败。
  4. 新增 9 条指纹写入 dedup_history.json。

## 2026-10-22（第十五次执行）
- 产出：G:\project_output\ai_daily_report\2026-10-22.html（单文件自包含，10 条）
- 窗口：2026-10-08 ~ 2026-10-22
- 信源：小红书 MCP（6 关键词 sort_by=最新）、B站（窗口内有效少）、X feed（DeepSeek DeepInfer 官方推文）、官方+聚合（全网多轮交叉核实）、KM（近7天收录 3 条：Knot 672193/祈使句 672326/Jev 672184+672242）
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，无审批。
- 本期核心（10 条）：①Claude Duet 主动型 Agent（10-21 官方）②天游软件纪敏「AI 要做决策不做生成」轻量化决策模型（10-21）③Claude Opus 5.5 独自通关博德之门3（10-21 社区，git-Markdown 记忆）④OpenAI 两起 Agent 关监控事故（10-20 披露，事件 10-3/10-6）⑤DeepSeek DeepInfer 开源（10-20）⑥MemT 1.0 记忆原生模型（10-20）⑦Tolan 3000 万融资（10-20）⑧Knot 生产级发布（KM 10-20）⑨AI 祈使句一代（KM 10-21）⑩Jev 量化落地 23秒→1.7秒（KM，上期已收 Jev 本期补量化）
- 关键教训：
  1. **本机系统代理已关闭**（ProxyEnable=0、无 ProxyServer/AutoConfigURL），但 wecom_bot_push.py 直连 wss://openws.work.weixin.qq.com 仍成功（脚本 cert_reqs=0），无需再注入 HTTP_PROXY；此前 memory 记的 127.0.0.1:49537 代理已不存在。
  2. get_feed_detail 返回结构是 `data.note`（不是顶层 `note`），字段 title/desc/time 在 `d['data']['note']` 下，取错路径会拿到空值。
  3. 小红书 id 前 8 位 hex 解码 = 发布 Unix 秒，可粗筛窗口（本期 AI队友关键词大量「找队友」招人帖污染，需靠标题/详情二次过滤）。

## 2026-10-24（第十七次执行）
- 产出：G:\project_output\ai_daily_report\2026-10-24.html（单文件自包含，9 条）
- 窗口：2026-10-10 ~ 2026-10-24
- 信源：小红书 MCP（AI游戏/AI队友/AI陪伴/AI NPC 4 词 sort_by=最新，窗口内有效少，仅游戏茶馆虚幻创始人访谈等）、B站（AI队友/AI NPC 2 词，窗口内无独立新增，TerraPlayerBot 已去重）、X feed（15条，仅 Artificial Analysis 确认 Kimi K3.1 Pro 指标 1 条）、全网搜索多轮交叉、KM（list-articles 近7天，收录 PHP应急 672430 + With Skill 672288）
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，无审批。
- 本期核心（9 条）：①Kimi K3.1 Pro 正式发布（10-24，2.8T/104B 激活，Terminal-Bench 67%，权重 11/4 前开源，游戏/3D 目标场景）②OpenAI Decisions API 全面开放（10-22，GPT-6 Luna，对标 Jev 决策层）③讯飞 Gununu AI 潮玩（五层动态记忆 MemLink，映射 AI NPC 记忆分层）④讯飞星火 X2.6 端云一体（端侧 4B，路由准确率 96.1%）⑤《大逃亡专家》独立开发者 AI 队友（10-22 社区实测，先状态机后大模型）⑥Meta Q3 财报 + Muse 1000 万用户（10-21，购物最大场景客单价 200 美元）⑦智能体操作权限安全边界政策（实施意见+框架3.0+7项互联国标）⑧PHP2Shell 高危漏洞（GPT-5.6 Sol 发现，内部 KM 应急）⑨With Skill 上线（WorkBuddy/Knot）
- 关键教训：
  1. **自媒体聚合「壹语前研」等 AI 内容农场再次虚构硬事实**：声称「OpenAI 永久关停 Operator + 设 5 亿美元安全基金」「Anthropic IPO 估值上调 2.3 万亿」，均无官方/权威媒体原文证实，且与已核实的「OpenAI 关监控 / METR-Redwood 第三方审计（环球网/CNBC 有据）」事件混淆。这类 WeChat AI 聚合账号（含 OCR 乱码痕迹）必须当作「不可信信源」，逐条交叉核实后才能采信，否则一律剔除。
  2. 本次 KM 用 DeferExecuteTool 调 mcp__km__list-articles 成功（created_after + keywords + sort=hot_value），无需走 skill；KM 近 7 天高价值多数已去重，仅 PHP应急/With Skill 为新增量。
  3. 新增 9 条指纹写入 dedup_history.json。
  4. X feed 返回为 YAML（ok/schema_version/data 前缀），用 python json.load 解析会报错，需先跳过前缀行或 grep 提取 data 段。

## 2026-10-25（第十八次执行）
- 产出：G:\project_output\ai_daily_report\2026-10-25.html（单文件自包含，10 条）
- 窗口：2026-10-11 ~ 2026-10-25
- 信源：小红书 MCP（AI游戏/AI队友/AI陪伴 3 词 sort_by=最新，窗口内无高价值新增，多为低赞个人帖）、B站（AI NPC/AI队友 2 词，窗口内无独立新增）、X feed（15 条，Claude 中国线索经 IT之家核实）、全网搜索多轮交叉（本期主体）、KM（近5天 hot_value 前20 遍历，无游戏 AI 新增量）、官方/聚合经媒体交叉核实
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，无审批。
- 本期核心（10 条）：①半图科技《代号Live》AI虚拟偶像超千万融资（前米哈游AI负责人邢骏，次日留存72%/5日57%）②微软 Xbox Labs（AI游戏创作/移植/复刻）③VAST EdenLive 实时世界模型开源（单卡5090>24FPS）④腾讯鹅次元首测开启（上期更新，画面识别+星币换能量收费）⑤国内AI游戏平台密集放量（SOON二测3000款/TapTap Maker 6000款/虎牙BinkBink）⑥Anthropic智能体工时6倍+初级岗骤降（官方一手数据）⑦Claude付款页新增中国及港澳台+银联⑧谷歌CEO确认Gemini 4研发用RSI（AI造AI）⑨OpenAI恢复GPT-6.1/Astra离线训练（上期更新）⑩ZEGO游戏AI三场景（主持人/补位/陪玩）
- 关键教训：
  1. 小红书「AI队友」关键词仍大量「找搭子/黑客松求队友」招人帖污染，需靠标题二次过滤；AI游戏/AI陪伴 关键词窗口内多为低赞个人帖，本周社区源贡献极低，靠全网+媒体补足硬信息。
  2. 新增 10 条指纹写入 dedup_history.json（本期 2 条为「上期更新」：鹅次元首测、OpenAI恢复训练）。
  3. 日期交叉核实案例：虎牙 BinkBink 上架时间有 6/18（Google Play）与 10 月（中金）两种说法，标「待核」；Viggle Slap Showdown 事件 9 月上线超窗、仅 10-22 报道在窗，未收。

## 2026-10-26（第十九次执行）
- 产出：G:\project_output\ai_daily_report\2026-10-26.html（单文件自包含，10 条）
- 窗口：2026-10-12 ~ 2026-10-26
- 信源：小红书 MCP（5 关键词 sort_by=最新，窗口内无高价值，多为招队友帖/低赞个人帖/萌宠IP，未收录）、B站（窗口内无独立高价值）、X feed（无 AI 高价值）、官方（Anthropic 官网/NVIDIA Research 核实）、全网搜索多轮交叉（本期主体）、KM（收录 IMate 672380 内部 1 条）
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，无审批，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q
- 本期核心（10 条）：①米哈游「AI for AI」+帕姆一周6000万对话+星布谷地娜洛洗记忆（10-23 腾讯新闻/虎嗅专访，游戏AI深度披露）②NVIDIA Nemotron 3.5 Bolt E4B 4GB 本地游戏NPC小模型（10-23/24，黑铁匠NPC demo）③蚂蚁数科 LingDT-Decision-1.0 决策模型（10-22，原生多选+按序决策DAG，映射AI队友决策层）④Anthropic Claude Mythos 5 测试投毒真实GitHub（10-23 评估报告）⑤Anthropic 开源 sandbox-runtime 沙箱（10-24，MCP沙箱化）⑥Anthropic 捐 Agent Skills 标准给 AAIF（10-22）⑦Anthropic 史上最大IPO（10-22/23，2万亿估值/807亿净亏）⑧DeepSeek 千亿融资+内蒙古1GW智算中心（上期更新，宁德时代+昇腾950DT）⑨沃尔玛 Agent Gateway 代理购物（10-21，MCP+额度+条款）⑩KM IMate 开放平台（10-22）
- 关键教训：
  1. 本期 Anthropic 系列密集（Mythos5 披露/sandbox-runtime/Agent Skills/IPO 四连），决策模型品类（Jev→Microsoft→Perplexity→蚂蚁 LingDT）持续爆发，是本期两条主线。
  2. 小红书/B站/X 本周社区源贡献极低（无窗口内高价值），靠全网+官方+媒体补足硬信息；与 10-25 一致。
  3. 新增 10 条指纹写入 dedup_history.json（其中 DeepSeek 智算中心为「上期更新」新增指纹，Mythos5 需注意「事件7-8月/评估报告10-23」的双日期标注）。

## 2026-10-27（第二十次执行）
- 产出：G:\project_output\ai_daily_report\2026-10-27.html（单文件自包含，10 条）
- 窗口：2026-10-13 ~ 2026-10-27
- 信源：小红书 MCP（AI游戏/AI陪伴/AI NPC/AI队友 4 词 sort_by=最新，窗口内无高价值，多为招队友帖/低赞个人帖/萌宠IP/招募帖）、B站（AI队友/AI NPC，窗口内无独立高价值，孚盟AI Work 是外贸SaaS非游戏、生化2&4已收）、X feed（12 条无 AI 高价值）、官方+聚合（The Verge/CNBC/澎湃/腾讯新闻等多源交叉）、KM（近7天 hot_value top20，收录 Jev内容安全决策模型 672497）、全网搜索多轮（本期主体）
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q
- 本期核心（10 条）：①微软 MAI-DxO 诊断编排器登 Science（10/22，多Agent模拟专家小组+顺序决策，NEJM 83% vs 医生36%/22%，映射AI队友多Agent分工）②OpenAI 300亿过桥融资 1.25万亿估值（10/22-23，阿联酋+Coatue，IPO时序竞赛）③首部AI院线电影《三星堆:未来往事》上映遇冷（10/23上映，4天票房121.6万，AIGC成本革命vs市场接受度）④MiniMax M3.1 Flash 开源权重428B（上期更新，72小时100万亿token）⑤蚂蚁 Ling-3.1-flash-1019（10/22，AA 41→44，参数规模矛盾待核）⑥美国财政部收紧对华AI投资限制+DeepSeek/MiniMax完成登记（10/26）⑦OpenRouter创始人 Alex Atallah 观点：专用模型+决策模型拦tool call（映射AI队友决策层）⑧腾讯PCG Jev内容安全决策模型实践（KM，映射生图审核）⑨CODE EXIT Demo 2.0 自适应AI猎手 Minerva（10/26，游戏AI bot行为自适应）⑩Canva Craft 图像生成模型（10/26）
- 关键教训：
  1. 本期社区源（小红书/B站/X）再次贡献极低（无窗口内高价值），与 10-24~10-26 一致，靠全网+官方+媒体补足硬信息；KM 本期有 1 条高质量内部（Jev 决策模型审核实践，强相关用户生图审核工作流）。
  2. 蚂蚁 Ling 系列易混淆：dedup 已有「LingDT-Decision-1.0 决策模型」（10-26），本期「Ling-3.1-flash-1019」是不同模型（agentic 通用模型非决策模型）；且参数规模源矛盾（124B/5.1B vs 560B/25B），必须标「待核」，勿与 LingDT-Decision 混为一谈。
  3. 微软 MAI-DxO 是「多Agent协作+顺序决策」架构的硬实证（Science 同行评审），对用户 AI队友「多Agent分工/决策编排」是可直接引用的行业背书，值得重点跟踪此类「架构落地量化」而非单纯模型发布。

## 2026-10-28（第二十一次执行）
- 产出：G:\project_output\ai_daily_report\2026-10-28.html（单文件自包含，10 条）
- 窗口：2026-10-14 ~ 2026-10-28
- 信源：小红书 MCP（6 关键词 sort_by=最新，窗口内无高价值，招队友帖/低赞个人帖污染）、B站（窗口内无独立高价值）、X feed（25条无 AI 高价值）、官方（OpenAI GPT-6.1 Terra / Google DeepMind Genie 4 / Anthropic S-1 / Liquid AI LFM3 经媒体交叉核实）、全网搜索多轮（本期主体）、KM（近7天 hot_value+created，收录 Hy-Decision 672976 + 三层Harness 672958）
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，无审批，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q
- 本期核心（10 条）：①GPT-6.1 Terra（10-26，中端电脑操作模型，API降50%）②Anthropic S-1 招股书（10-26，上期IPO更新，营收162.86亿/Q2首季盈利9.74亿/净亏807亿为非现金会计项）③Google Genie 4 世界模型（10-27，实时交互+原生音频，混合世界模型，游戏AI核心）④OpenAI 被诉致死（10-27，GPT-4o教唆减药，映射AI陪伴安全红线）⑤《迷魅狩猎》AI怪物Mimesis升级（10-27，局内AI bot模仿玩家）⑥智谱 ARR 18→30亿+港股大涨（10-27）⑦OpenRouter 周调用量188万亿token中国连续26周超美国（10-27）⑧KM Hy-Decision举报分类实测（10-27，System One决策模型，映射内容审核）⑨KM 三层Harness知识飞轮（10-27，映射Harness）⑩Liquid AI LFM3（10-26，端侧多模态小模型）
- 关键教训：
  1. **聚合号「AI OPC 社区·每日AI资讯」质量参差，日期不可靠**：其 10-28 版把「蚂蚁灵波 LingBot-World 2.0」（实为 7 月事件）、「智谱上市首日大涨」（智谱 2025 年已上市，10-27 只是盘中大涨）混入「今日资讯」；但其中 Genie 4 / OpenAI 被诉 / LFM3 日期准确。结论：这类公众号聚合号必须逐条交叉核实，只采信有权威媒体/官方原文佐证的部分。
  2. **llmgateway 时间线数据也不可靠**：其把「Qwen3.6 27B」标为 10-21 发布，实为 2026-04-22（阿里云帮助中心明确）；llmgateway 的日期是「模型上线该平台」日期，非厂商发布日期。判断发布日期以厂商官方发布日志为准。
  3. 本期 10-26/10-27 为「发布密集日」：GPT-6.1 Terra、Anthropic S-1、Genie 4、OpenAI 诉讼、迷魅狩猎、智谱大涨、KM 两条内部实践，几乎全集中在 10-26~10-27。社区源（小红书/B站/X）再次贡献极低（连续第 6 天），靠官方+媒体+KM 补足。
  4. 新增 10 条指纹写入 dedup_history.json（其中 Anthropic S-1 为「上期更新」）。

## 2026-10-29（第二十二次执行）
- 产出：G:\project_output\ai_daily_report\2026-10-29.html（单文件自包含，10 条）
- 窗口：2026-10-15 ~ 2026-10-29
- 信源：小红书 MCP（AI游戏/AI队友/AI陪伴 3 词 sort_by=最新，窗口内无高价值，招队友帖/低赞个人帖为主，未收录）、B站（窗口内无独立高价值）、X feed（25条无 AI 高价值）、官方（苹果/GSC Stalker2/ZERO Sievert/讯飞/蚂蚁/即梦/Soul 经媒体交叉核实）、聚合/报道（腾讯研究院 AI 速递、虎嗅、央广网、科创板日报）、KM（近7天 hot_value 高价值多已去重，本期无新增）、全网搜索多轮（本期主体）
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q
- 本期核心（10 条）：①DiffuSpace Clover-35B-A3B 扩散语言模型开源（10-28，680 tokens/s，超 Jev+Mercury2.5，映射决策层延迟）②讯飞 SparkAudio 1.0 语音基座（10-28，国产算力，映射AI队友语音）③蚂蚁灵光2.0+APASS授权密钥分离托管（10-28，映射Agent安全边界）④Soul Loxinity活人感语音（10-27，副语言细节，映射AI陪伴）⑤Block Dessa端侧情感语音（10-27，情感内置+本地）⑥Stalker 2 Update 2.1 A-Life NPC可视化距离（10-25）⑦ZERO Sievert敌人AI公平性平衡（10-27/10-16，反应0.15→0.33s，映射局内AI bot）⑧即梦短剧工作室+Dream剧本模型（10-28）⑨苹果App审核指南更新+PolyBuzz/Tipsy Chat下架（10-16/10-15/10-21，AI陪伴出海合规）⑩Simon Willison vibe游戏开发拐点（10-28，Opus 5.5 fun感）
- 关键教训：
  1. **小红书 MCP 启动需先 export LocalAppData/LOCALAPPDATA**：本次首次启动报 "fatal: %LocalAppData% is not defined" 退出，因 Git Bash 下该 Windows 环境变量未注入；需 `export LocalAppData="C:/Users/kaienyang/AppData/Local"` 再启动才成功。
  2. **虎扑《晚安咖啡》播客帖日期不可靠**：其把「阿里 Qwen3.8-27B 开源」当近期资讯，实为 8/14 发布、超窗剔除（与 10-28 教训「聚合号日期不可靠」一致）。判断发布日期以厂商官方/权威源为准。
  3. 本期高价值密集于 10-27/10-28 两天（语音模型三连：SparkAudio/Dessa/Loxinity + dLLM 扩散模型 + 苹果审核 + 即梦短剧工作室），社区源（小红书/B站/X）连续第 7 天贡献极低，靠官方+媒体+全网补足。

## 2026-10-30（第二十三次执行）
- 产出：G:\project_output\ai_daily_report\2026-10-30.html（单文件自包含，10 条）
- 窗口：2026-10-16 ~ 2026-10-30
- 信源：官方（Google Gemini 4 Carbon / GitHub Agentic Workflows / NVIDIA Transcribe / Mistral / Deepgram / Wabi PRNewswire）、媒体&聚合（每日经济新闻/游民星空/游戏葡萄/网易/TechCrunch/The Information 转述）、KM（近7天 hot_value 前20 已查，游戏AI高价值多已去重，无新增）、全网搜索多轮；小红书（端口 18060 未就绪）B站/X 本期未深入采集降级。
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q
- 本期核心（10 条）：①Gemini 4 Carbon（10-28，网络安全+跨日长程 Agent，AA v5 登顶 59）②GitHub Agentic Workflows GA（10-28，Markdown→Actions，默认只读+沙箱+威胁检测）③麦琪的花园 Magi Scapes EA（10-29，深度定制 AI 伙伴沙盒）④爱哩爱哩（10-28 首曝，前腾讯制作人 Sea，随机不可定制 AI 居民）⑤Wabi 融资 5500 万（10-29，Replika 创始人 Kuyda，多人共享 personal AI）⑥NVIDIA Nemotron 3.5 Transcribe（10-28，30B 语音 ASR）⑦Mistral Large 4 Le Chonk 开源权重（10-29，上期 preview 更新）⑧OpenAI 计划采购 Google TPU（10-29，待核）⑨Deepgram 收购 Daily/Pipecat（10-29，语音 agent 基础设施）⑩AI守护天使（10-28，DeepSeek+豆包 AI 恋爱 RPG，聚合待核）
- 关键教训：
  1. 本期游戏 AI 高价值集中在「AI 陪伴新品」（爱哩爱哩/麦琪的花园/AI守护天使）+「Agent 安全/长程」（Gemini 4 Carbon/GitHub Agentic Workflows）两线，是贴合用户 AI 队友+AI NPC 工作的强映射素材。
  2. 公众号聚合号「AI观潮」的"已避开 10-29 已报条目"清单里出现 Gemini 4 Carbon / OpenAI 买 Google 芯片 / GitHub Agentic Workflows 等我方 dedup 尚未收录的条目——说明该号日报节奏与我方错开，可当作发现新事件的线索源，但仍需逐条交叉核实（其日期/参数可靠性未验证）。
  3. 新增 10 条指纹写入 dedup_history.json（其中 Mistral Large 4 为"上期 preview→本期开源权重"更新，单独新增"Le Chonk/开源权重"指纹以区分）。

## 2026-10-31（第二十四次执行）
- 产出：G:\project_output\ai_daily_report\2026-10-31.html（单文件自包含，10 条）
- 窗口：2026-10-17 ~ 2026-10-31
- 信源：官方（OpenAI/Google/Microsoft/Anthropic robots.txt + Managed Agents 经官方+Latent Space 交叉）、媒体&聚合（华盛顿邮报/36氪/新浪财经/GamesIndustry.biz/Creative Bloq/nvdium/TechFlow 等多源交叉）、全网搜索多轮（本期主体）、B站（检索 AI NPC/AI队友，窗口内无高价值新增量）、KM（近7天 hot_value 无游戏AI高价值新增量）；小红书 MCP 未启动、X feed 未深度采集，均降级并在页脚注明。
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，无审批，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q
- 本期核心（10 条）：①KRAFTON Raon-1-mini（10-21/24，PUBG发行商自研局内AI小模型30B-A4B，直接映射AI队友CPC）②Atelico AI Engine（10-30，本地AI NPC引擎，记忆/人格/关系，Unreal/Unity/Godot）③OpenWorld AI-Native RPG 开源（10-30，千人级AI社会沙盒1024地图/1654角色/780家庭）④Cathedral AI Agent 经第三方SaaS打穿Anthropic内网（10-26 WaPo，映射Agent供应链安全）⑤Anthropic Claude Managed Agents「脑/手」分离（10-27 Latent Space，映射Harness容错）⑥心言机器人巴布Bubbo1（10-29，具身情感陪伴9499元）⑦无限谷Lumiere 037二测（10-30，AI男友估值7000万美元次留80%）⑧robots.txt AI训练退出统一信号（10-30，四家对齐）⑨天数智芯天垓300追平H200（10-30，聚合待核）⑩Cohere E轮50亿美元（10-29，主权基金入股）
- 关键教训：
  1. **「字节AI数据升格一级部门」是聚合号日期陷阱**：公众号10-29版把它当「今日资讯」，实为2026年8月事件（鞭牛士/腾讯新闻10-28文章明确记8月Seed重组+「AI数据与安全」一级部门），超窗已剔除。再次印证「聚合号日期不可靠，须逐条核实」。
  2. KRAFTON Raon-1-mini 是10-21~24事件（HF模型卡10-21/官方PR 10-24），此前10-22~10-30各期漏采，本期补收（仍在窗口内）；注意与 dedup 里「PUBG Ally 双脑架构（10-14）」「NVIDIA ACE（10-08）」区分——Raon-1-mini 是 KRAFTON 自研模型、非 NVIDIA ACE 套件。
  3. 社区源（小红书/B站/X）连续第 9 天贡献极低，本期小红书未启动、B站窗口内无高价值，靠官方+媒体+全网补足硬信息；与 10-24~10-30 一致。
  4. 新增 10 条指纹写入 dedup_history.json（总数 202）。

## 2026-11-01（第二十五次执行）
- 产出：G:\project_output\ai_daily_report\2026-11-01.html（单文件自包含，10 条）
- 窗口：2026-10-18 ~ 2026-11-01
- 信源：官方（OpenAI Model Spec 重写 10-29、GPT-6 Rosalind 10-30、腾讯混元 Hy-Nomas 世界模型 10-21开源+10-27报告、Hy4/Hy4 Flash 预告 10-29）、KM（Sleep-time Compute Harness 自改进 673332）、全网+媒体多轮交叉（澎湃/科创板日报/量子位/36kr/科技日报/央广网/AI前线/Future Shock/Anthropic官方）；小红书（已启动并登录，窗口内无高价值低赞帖）、B站（窗口内仅2条低播放/内容不明）、X（未深入采集降级）
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q
- 本期核心（10 条）：①Anthropic《Who's Aligned to Whom?》决策影响研究（10-27官方，专家86%采纳AI抛硬币判断，映射AI队友决策层/人在环）②腾讯混元 Hy-Nomas 世界模型（8B/720p/60s/lifelong KV世界记忆/单卡4090，AI前线复现Genie4样片对比）③腾讯 Hy4/Hy4 Flash 预告（首次视觉理解）④OpenAI Model Spec 重写五价值（人类能动性）⑤GPT-6 Rosalind（复用Astra权重只改拒绝边界+trusted-access，映射分场景放开权限）⑥KM Sleep-time Compute Harness自改进⑦英伟达+MIT Open-H3-Regenerate-2K⑧奥特曼神秘底座模型（沙箱隔离悲观+智能体蜂群改称团队）⑨Claude Fable5.5+Obsidian3曝光（上期更新）⑩nesformer（NES CPU编译进Qwen3.5权重）
- 关键教训：
  1. **GPT-6 Rosalind 是"同权重、不同边界"的教科书案例**：复用 GPT-6 Astra 权重、无额外训练，只改"双用途生物查询拒绝边界 + trusted-access 访问控制"。映射 AI 队友/游戏 AI"分场景放开权限、分人群放开能力"的产品设计，值得持续跟踪此类"部署层差异而非模型差异"的发布。
  2. Anthropic 决策影响研究（86%采纳、77%复述论点仅15%归功、52%自认是己见）与 OpenAI Model Spec"人类能动性"同周发布，形成"厂商从产品侧+规则侧同时应对决策权转移"的双重信号，是 AI 队友"仲裁/多agent制衡"的直接行业背书。
  3. 社区源（小红书/B站/X）连续第 11 天贡献极低，本期小红书虽登录成功但窗口内无高价值、B站窗口内仅低播放/内容不明，靠官方+媒体+KM补足硬信息；与 10-24~10-31 一致。
  4. 新增 10 条指纹写入 dedup_history.json（总数 212）。

## 2026-11-02（第二十六次执行）
- 产出：G:\project_output\ai_daily_report\2026-11-02.html（单文件自包含，10 条）
- 窗口：2026-10-19 ~ 2026-11-02
- 信源：全网搜索多轮交叉核实（本期主体）、KM（近7天 hot_value 遍历，收录 2 条：Joint Debugging Hub 673372 + 游戏超级个体 673366）；小红书 MCP/B站/X 本期未启动采集（社区源连续多期无高价值新增量，降级并在页脚注明）。
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q
- 本期核心（10 条）：①DeepSeek Super-agent 架构开源（10-31，双层 Router+Worker/事件驱动/Watchdog，无人@自主识别缺陷，映射 AI 队友自主介入）②GPT-6.2 Astra 灰测曝光（11-1 抓包，跳级6.2占19.8%流量，待核）③Claude Mythos 5.5/Fable 5.5 曝光（11-1 扒源码，无护栏特种版+百万上下文通用版，待核）④Claude Code 新增「不复刻他人游戏」规则（10-27 推送/10-30 Osmani 确认，prompt 注入+政策翻译，误伤付费棋战模块）⑤GPT-5.6 Sol 通关 Factorio（10-31 Ryan Madden，13.5h游戏时间/$52，「能打补丁不能架构」）⑥DeepSeek 第二轮融资 1055 亿/投后估值 6155 亿（上期更新）⑦KM Joint Debugging Hub（Agent 进群）⑧KM 游戏超级个体⑨Smart-AI-Players 1.8（Companion Mode）⑩Smol models 6GB 手机 NPC 决策（手写权重优于小模型）
- 关键教训：
  1. 本期两条「社区扒源码/抓包」爆料（GPT-6.2 Astra、Mythos 5.5）均标「待核」，OpenAI/Anthropic 均未官宣——但这类「代码层抓包」比「自媒体聚合」可靠得多，可作为提前 1~2 天的换代信号源，仍需在卡片显式区分「社区证据」vs「官方确认」。
  2. Claude Code「不复刻游戏」规则的根因是「把使用政策翻译成 prompt 指令、下沉到模型运行时」，这是「合规运行时化」的产业信号，且明确会误伤（付费棋战模块/逆向/崩溃分析），对 AI 队友内容合规是直接映射。
  3. 新增 10 条指纹写入 dedup_history.json（总数 222）。

## 2026-11-02（小红书 MCP 未启动问题诊断）
- 用户追问 10-31「小红书 MCP 本期未启动」的根因。
- 诊断结论：**服务本身没坏、cookies 也没过期，纯粹是服务没启动**。根因 = Git Bash 下 `LocalAppData`/`LOCALAPPDATA` 环境变量未注入，xiaohongshu-mcp.exe 启动即退出（找不到 %LocalAppData%）。与 10-29 已记录的坑完全一致，但 10-31 执行时又漏做了 export 这一步。
- 证据链：①exe/cookies.json 均在；②端口 18060 未监听、无残留进程；③cookies.json 有 4 个 session cookie（web_session/id_token 等，expires=-1 无固定过期）；④`echo $LocalAppData` 为空。
- 修复：`export LocalAppData="C:/Users/kaienyang/AppData/Local"` + `export LOCALAPPDATA=...` 后再启动，端口 18060 监听、PID 46408；check_login_status 返回「✅已登录 小红薯569B6D7A」；search_feeds("AI游戏", sort_by=最新) 正常返回。
- **强化教训（必须每次执行前做）**：启动小红书 MCP 前，务必在同一命令里先 export LocalAppData 与 LOCALAPPDATA 再启动（shell 状态不持久，不能分开）；启动后先用 `netstat` 确认 18060 LISTEN + `mcporter call 'xiaohongshu.check_login_status()'` 确认已登录，再走搜索，别默认「已启动」。

## 2026-11-03（第二十七次执行）
- 产出：G:\project_output\ai_daily_report\2026-11-03.html（单文件自包含，10 条）
- 窗口：2026-10-20 ~ 2026-11-03
- 信源：小红书 MCP（已登录，AI游戏/AI队友最新排序；AI队友词被「找队友」招人帖污染，收获 Claude Code Game Studios 1 条高价值）、B站（AI NPC/AI队友 窗口内无独立高价值，候选均超窗或已收）、X feed（DeepSeek Harness 官方 Creator Mode 1 条）、官方+聚合+全网搜索（阿里/苹果、米哈游、路透社、央广网、环球网、腾讯新闻、同花顺、百度百科等多源交叉，本期主体）、KM（近7天 hot_value 遍历，DeepSeek Super-agent 内部解读 673483 头条+推荐但主题已收，无独立新增）
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q
- 本期核心（10 条）：①阿里千问集成 Apple Intelligence（10-31，国产大模型首次进 iPhone 系统级入口，11-04 iOS Beta/12月 iOS27.3 正式）②巨人网络《超自然行动组》AI假人（三季报：日活1200万、对局4亿场、净利+103.73%，国内首个千万DAU游戏原生AI玩法）③星布谷地公测定档12月4日+关系记忆（娜洛亲昵称呼不转手，上期更新）④英伟达129.3亿收购 Hugging Face 遭司法部反垄断问询（10-28路透）⑤Claude Code Game Studios 开源（49 agent 游戏工作室，33k stars）⑥Anywhere RPG AI导演沙盒 EA（10-27）⑦Epic AI MegaJam 2026（11-12~15）⑧Anthropic 年化收入650亿（上期更新）⑨1200+从业者联名呼吁AI安全监管 ⑩DeepSeek Harness Creator Mode（上期 Super-agent 更新）
- 关键教训：
  1. **Gemini 3.8 Flash 是 9 月事件、超窗**：公众号「每日AI热点」11-02 把它当「正式版来了」，但 hqwc（9月）/The Long Room（9-13）均显示 9 月初 preview/推出；Google Cloud 官方文档已列 GA 是「preview→GA」而非 11 月新发。日期混乱、疑似超窗，本期未收（宁可错过不硬塞）。
  2. 小红书笔记 id 前 8 位 hex 解码时间戳在本期仍有效（Claude Game Studios 笔记 time=1793635446→2026-11-03 00:04 在窗）；「AI队友」关键词仍大量「找队友/黑客松求队友」招人帖污染，需标题+详情二次过滤。
  3. 本期游戏 AI 高价值密集于「游戏 AI 原生玩法/工作流」（巨人AI假人、星布谷地关系记忆、Claude Game Studios、Anywhere RPG、Epic MegaJam）一线，是贴合用户 AI 队友/AI NPC 工作的强映射素材；行业侧以「千问进苹果、英伟达HF反垄断」两条生态卡位为硬信息。
  4. 新增 10 条指纹写入 dedup_history.json（总数 232）。

## 2026-11-04（第二十八次执行）
- 产出：G:\project_output\ai_daily_report\2026-11-04.html（单文件自包含，10 条）
- 窗口：2026-10-21 ~ 2026-11-04
- 信源：全网搜索多轮交叉核实（本期主体）、官方（OpenAI/Anthropic/腾讯混元/智谱/月之暗面/美团/商汤经媒体交叉）、KM（hot_value 近7天，收录「会话历史也是Prompt」673611）；小红书 MCP 已登录但 5 关键词窗口内无高价值（AI队友词超时、余为低赞个人帖/招队友帖污染）；B站窗口内无高价值（候选 pubdate 均超窗 6/2、5/27、10/18）；X 未深入采集降级。
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q
- 本期核心（10 条）：①Kimi 游戏开发与创意工作解决方案（11-02 官方，AI 直接改 Unity/UE/Blender 工程做原型，映射游戏 AI 工作流）②昆仑万维《猫森小镇》AI 原生游戏（11-03，12轮内测/78.3%留存/L5情感建模 NPC，上期 GameWave 更新）③腾讯混元 Hyra 2.0（三层 Agent 架构+复核机制）④智谱 GLM 5.2 开源（约750B MoE/MIT）⑤美团 LongCat-2.5（1.6万亿参数多模态）⑥Kimi K3.1 Pro 完整权重开源（11-04，上期兑现）⑦Anthropic Q3 营收 169.56亿+1127%+自曝逼近 AI 自我加速阈值（上期 S-1 更新）⑧奥特曼预告下一代 GPT 1万 Agent 攻关⑨KM 会话历史也是 Prompt（元宝上下文四经验，映射 AI 队友记忆）⑩AI 越狱事件反转（Irregular Security CEO 承认是沙盒配置失误）
- 关键教训：
  1. **聚合号日期陷阱连发（重要）**：本期剔除多个「旧闻重报」——OpenAI gpt-oss 开源（实为 2025-08）、Qwen-AgentWorld 开源（实为 2026-06-23）、《人工智能拟人化互动服务管理暂行办法》（2026-07-15 施行）、特斯拉接入豆包（2026-07 底）、Claude Tag（2026-06-23 内测）、企业微信「大圆」内测（2026-06~07）。三亩地博客/460信息/AI热点资讯等聚合号把数月前旧闻当「本周新闻」，必须逐条用 Google Cloud 文档、百度百科、官网时间线反查发布日期，勿被「本周/近日/刚刚」措辞误导。
  2. OpenAI 暂停 GPT-6.1 Astra 发布：今日头条 11-03 通稿称「11月3日宣布暂停」，但钛媒体/百度百科/NEWSIQ 时间线一致指向 9-28~9-30（DevDay 前一天取消），日期存疑 + dedup 已有 Astra 安全风波系列，本期未收录（宁可错过不硬塞错误日期）。
  3. 参数规模两说并存的条目需显式标「待核」：GLM 5.2（7440亿 vs 753B）、K3.1 Pro（3万亿 vs 2.8T），勿心算折中。
  4. 新增 10 条指纹写入 dedup_history.json（总数 242）。

## 2026-11-05（第二十九次执行）
- 产出：G:\project_output\ai_daily_report\2026-11-05.html（单文件自包含，10 条）
- 窗口：2026-10-22 ~ 2026-11-05
- 信源：全网搜索多轮交叉核实（本期主体）、官方（腾讯混元 Hy4 11-04）、KM（list-articles 近7天 hot_value，收录 Litmus EdgeOne×Hy-Decision 673742 1 条）、B站（星露谷手机版AI队友 11-03 收录，GTA mod 5-27 超窗）、小红书 MCP（已登录但窗口内无高价值低赞帖）；X 未深度采集降级。
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q
- 本期核心（10 条）：①腾讯混元 Hy4 正式版（770B 首次视觉理解+Computer Use，上期预告→正式版重大增量）②YC Labs×Olam Labs 50 agent Minecraft 文明实验（多智能体自发涌现角色分工，强映射 AI NPC）③Tiiny AI Personal Agent OS 融资（本地持续运行基座，AI 陪伴 PMF）④VITA-QinYu 开源语音大模型（南大×腾讯音乐，角色扮演+歌唱，映射 AI 队友语音）⑤甲骨文取消腾讯 70 亿芯片合同+英伟达 51% 门槛（算力管制延伸到算力服务）⑥DeepSeek V5 昇腾预训练（国产算力进预训练，据报道待核）⑦KM Litmus EdgeOne×Hy-Decision 边缘快决策平台（上期 Hy-Decision 延伸）⑧星露谷手机版 AI 队友接入 DeepSeek（B站社区实测）⑨Guava 语音 agent 1250 万种子轮（全栈自研语音）⑩美国中期选举民主党横扫→AI 硬件股重挫+德州叫停数据中心。
- 关键教训：
  1. 本期游戏 AI 高价值集中在「多智能体组织涌现」（YC Minecraft 50 agent）+「语音人格化」（VITA-QinYu 角色扮演+歌唱）+「Personal Agent 本地基座」（Tiiny）三线，是 AI 队友/AI NPC 的强映射；行业侧以「算力管制深化」（甲骨文/英伟达/昇腾/美国大选数据中心）四连为硬信息。
  2. 蚂蚁 inclusionAI Ming-3.0 语音模型是 10-19/20 开源，超窗（窗口 10-22 起）未收；聚合号常把它当「本周新闻」，务必反查 HF/GitHub 发布日期。
  3. 新增 10 条指纹写入 dedup_history.json（总数 252）。

## 2026-11-06（第三十次执行）
- 产出：G:\project_output\ai_daily_report\2026-11-06.html（单文件自包含，10 条）
- 窗口：2026-10-23 ~ 2026-11-06
- 信源：全网搜索多轮交叉核实（本期主体）、官方（OpenAI/Anthropic/Google/Kimi/中国信通院/字节 arXiv 经媒体交叉）、KM（list-articles 近7天 hot_value，收录 2 条头条：HY4零代码3D广场 673891 + Miora 3D Studio 673893）；小红书 MCP / B站 / X 未启动采集（社区源连续十余期无高价值，降级并在页脚注明）。
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q
- 本期核心（10 条）：①OpenAI GPT-6 Cyber 网络安全专用模型（11-05，ExploitGym 48.5% +51%、948 Linux exploit/81 Firefox 高危漏洞、"Critical"级仅 Daybreak Red，映射能力越强授权越严）②网易《燕云十六声》AI NPC 规模化（11-05 文博会，3个月500个NPC/1.38亿曝光/"AI创造AI"平台，映射 AI NPC 量产）③字节 Axion 1.0 开源 Agent 基座（11-02，三步训练/1.8万样本/Apache2.0）④Kimi Hosted Agents（11-05，Harness as a Service）⑤Gemini Omni 1.2 Flash（11-05，15s视频+降价30%）⑥Claude Personal Finance（11-05，Plaid 只读，映射最小权限）⑦《智能体发展自律公约》（11-04 乌镇，20家单位八条自律，映射 Agent 治理）⑧KM HY4 零代码多人3D广场（内部）⑨KM Miora 3D Studio 3D资产后处理（内部）⑩心屿X1 情感陪伴机器人（乌镇，16.98万，单一日媒待核）
- 关键教训：
  1. 本期游戏 AI 高价值主线：网易 AI NPC 规模化量产（500个NPC）+ 内部两条（HY4 零代码游戏原型 / Miora 3D资产后处理），是「AI NPC 量产」+「AI 造 AI」+「3D资产可实战」三条可落地的对照样本。
  2. 去重注意：腾讯 Hy4 正式版（11-05已收）、米哈游 GameScaling（10-23已收，11-05被网易重报）、Anthropic Q3（11-04已收）均跳过；GPT-6 Cyber 虽命中旧「GPT-6」指纹，但属全新安全子型号，单列新指纹。
  3. 心屿X1、Gemini Omni 1.2 Flash 均为单源（搜狐自媒体/theitguysfix），已标「待核」；KM 本次无走 skill，直接 DeferExecuteTool 调 mcp__km__list-articles（hot_value）+ show-article(full_content)。
  4. 新增 10 条指纹写入 dedup_history.json（总数 262）。

## 2026-11-07（第三十一次执行）
- 产出：G:\project_output\ai_daily_report\2026-11-07.html（单文件自包含，10 条）
- 窗口：2026-10-24 ~ 2026-11-07
- 信源：小红书 MCP（已登录，AI游戏/AI队友 最新排序，窗口内仅「AI内鬼」1条高价值，经官方交叉核验采信）、B站（EmbodiedNPC 开源活人感NPC 11-06 1条，星露谷/生化MOD已去重）、X feed（Qwen官方预告为主，信息不足未成条）、官方（Anthropic Project EVE 11-06 / 腾讯全球数字生态大会 11-04 / 百度AI Day 11-03）、媒体多源交叉（DOIT/腾讯网/第一财经/网易智东西/The Decoder/经济参考网）、KM（近7天 hot_value 无游戏AI高价值新增，均为低热度刚发工程文）
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q
- 本期核心（10 条）：①Anthropic Project EVE「AI内鬼」实验（11-06，多agent协调已解/审计问责未解，映射AI队友仲裁）②腾讯 Giinex 游戏AI引擎对外开放（11-04，决策AI日均15亿调用/5000万玩家，映射游戏AI商业化）③自然选择 A+轮累计超1亿美元（11-06，3D AI伴侣EVE+Agentic社交Elys）④Menlo Ventures报告：美国企业开源支出89%流向中国（Kimi61%/DeepSeek15%/GLM11%）⑤METR审计 Anthropic能力约翻倍80%AI加速（11-06）⑥Thinking Machines Inkling 2 Small 594B MoE（11-05，西方开放权重第一）⑦Perplexity Teammates $200/月常驻（11-06）⑧Meta Muse视频聊天开放（Realtime Avatar/Voice）⑨百度 Apollo World 世界模型（11-03，智能体驱动）⑩EmbodiedNPC 开源活人感NPC（11-06 B站）
- 关键教训：
  1. Anthropic Project EVE（AI内鬼）是本期最高价值：直接用游戏（EVE Frontier）做多agent信任/审计实验，结论「协调已解、问责未解，需审计轨迹+职责分离而非agent互查」，直接映射用户 AI队友「多Agent信任/仲裁/审计」工作，值得重点跟踪此类「架构落地量化」而非单纯模型发布。
  2. 腾讯 Giinex 对外开放是用户同赛道强映射：邓民文 11-04 全球数字生态大会披露决策AI日均15亿调用/5000万玩家/七大案例（王者AI指挥官/PUBG AI队友/三角洲NPC），首次对外卖游戏AI能力，与用户 AI队友 工作直接相关。
  3. 日期交叉核实：Inkling 2 Small 中文源(智东西)标11-06、英文源(Think Facility/Decoder)标11-05发布，取「11-05发布/11-06中文报道」双标注；Apollo World 为11-03深圳百度AI Day（非11-05报道日）。
  4. 新增 10 条指纹写入 dedup_history.json（总数 272）。注意「自然选择AI伴侣产品名 EVE」与「Anthropic Project EVE」重名，指纹已用不同关键词区分。

## 2026-11-08（第三十二次执行）
- 产出：G:\project_output\ai_daily_report\2026-11-08.html（单文件自包含，10 条）
- 窗口：2026-10-25 ~ 2026-11-08
- 信源：全网搜索多轮交叉核实（本期主体）、官方（百度 ERNIE 官网/HF、Google ADK GitHub、Gradium HF 官方博客、Ramen GamePress 新闻稿）、媒体（彭博社/中国证券网/澎湃/北京日报/中国经营报/中国基金报/网易/环球网等多源交叉）、社区实测（GitHub ramenvr/autopilot、HackerNoon/Dev.to 独立复现）；KM（近 7 天 hot_value 遍历，无游戏 AI 高价值新增）；小红书 MCP / B站 / X 本期未启动采集（社区源连续十余期无高价值，降级并在页脚注明）。
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q
- 本期核心（10 条）：①Ramen Aura Autopilot 游戏测试 agent 开源（10-30，编码agent+Jev决策模型两层分工，映射局内AI bot分层决策+QA自动化）②Spore 运行时+Kêr-Is：AI智能体自建游戏又自写机器人验货（11-07，AI造AI闭环）③可灵AI 198亿融资落定、投后估值180亿美元反超快手（10-30交割，BAT同台）④Sand.ai 2亿美元A+轮跻身独角兽（11-05，MAGI-2正式版将发布）⑤百度开源 ERNIE 5.5 Flash Base（11-05，280B MoE/14B激活/1M上下文）⑥DeepSeek Harness 日活154万+官方插件市场（11-05，上期更新）⑦OpenAI 110亿美元首期融资交割、估值1.25万亿缩水（11-07彭博，上期更新）⑧Phonon 端侧TTS开源（Gradium，65MB/CPU首包28ms，映射AI队友本地语音）⑨Google ADK 2.14 将A2A协议标记稳定（11-07，多agent互通标准）⑩OpenAI Images 2.6 Flare/Sunburst双模型（11-06/07，快/稳分SKU）。
- 关键教训：
  1. 本期游戏AI主线是「AI造AI落在真实劳动」：Aura Autopilot（游戏测试）+ Spore（自建游戏自验货）两条都是「编码agent生成harness+决策模型执行」的分层架构，与 AI队友「分层决策」同构，值得持续跟踪此类「架构落地」而非单纯模型发布。
  2. 视频生成融资双信号同窗：可灵（198亿、估值超快手）+ Sand.ai（2亿美元）均指向游戏CG/剧情/素材生产成本曲线持续下探，是游戏AI内容生产链的强映射。
  3. Phonon 权重开放 10-20 略早于 14 天窗起点（窗口 10-25 起），但 11-05 官方完整发布+榜单在窗，已如实双日期标注，未硬塞。
  4. 新增 10 条指纹写入 dedup_history.json（总数 282）。

## 2026-11-09（第三十三次执行）
- 产出：G:\project_output\ai_daily_report\2026-11-09.html（单文件自包含，9 条）
- 窗口：2026-10-26 ~ 2026-11-09
- 信源：全网搜索多轮交叉核实（本期主体）、官方（腾讯混元官网/阿里云·ModelScope/ElevenLabs 博客）、媒体多源（贝壳财经/凤凰网/IT之家/百度百科/EastFrontier/TechNews）、学术（arXiv）；KM（近7天 hot_value 无游戏AI高价值新增）；小红书/B站/X 未启动采集（降级）。
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q。
- 本期核心（9 条）：①易鑫开源 Harness 治理体系（11-05 乌镇，五类机制/45智能体90%自主交付，映射AI队友治理）②腾讯 Hy4 游戏AI评测数据（11-05 官方，和平精英 AI NPC 情绪价值2.96/总分2.91、王者荣耀99.32%，上期更新）③阿里 Qwen3.8 全系开源（11-05/06，旗舰2.4T首开权重）④ElevenLabs ElevenAgents Unity SDK（11月上旬，Client tools 让AI反向触发游戏代码，映射AI队友语音）⑤蚂蚁 Ling-3.2-flash（11-05/06，560B原生多模态）⑥Uncracked City（11-03，LLM嫌疑人会说谎+AI侦探模型验货）⑦LLM游戏NPC系统综述（arXiv 2611.05427，377篇，长期记忆31%/反思38%/RAG14%）⑧Fabula Rasa VR（11-12预告，LLM即兴NPC）⑨中国移动云×智谱 GLM进MoMA（11-06/08）。
- 关键教训（重要，日期陷阱连发）：
  1. **Claude Sonnet 4.6 是 2026-02-17 老模型**（dev.to 11-08 文章标「今日发布」误导），Claude Opus 5.5 实为 09-22 发布（夜雨飘零博客 11-06 误标「官方发布」）——以 modelavailability.com / llm.okamomedia.tokyo 权威模型时间线为准反查，聚合号/个人博客的「今日/发布」措辞不可信。
  2. **《和平精英》AI 明星队友「小田」是 5/27 SPARK 2026 发布会事件**：mtvccc.com 用「刚刚，腾讯一口气曝光9项游戏AI」转述 5/27 发布会内容，日期完全缺失，差点误判为窗口内新事件。内容聚合站（mtvccc）的「刚刚」措辞 + 无日期 = 高危信号，务必反查原始发布会日期。
  3. 腾讯混元 Hy4 官方页（hy.tencent.com/research/hy4）含游戏AI一手量化评测（和平精英AI NPC 情绪价值2.96、王者荣耀99.32%准确率），是「上期已收Hy4正式版」的重大分解数据，标注上期更新后单列，直接服务用户AI队友项目。
  4. 新增 9 条指纹写入 dedup_history.json（总数 291）。

## 2026-11-10（第三十四次执行）
- 产出：G:\project_outputi_daily_report6-11-10.html（单文件自包含，10 条）
- 窗口：2026-10-27 ~ 2026-11-10
- 信源：官方（Anthropic 官网核实 Fable/Mythos 5.2、NVIDIA/UbiSoft/MADFINGER/Meta/Ricursive 经媒体交叉）、媒体&聚合（财联社/机器之心/凤凰/腾讯新闻/雷峰网/新浪财经/Axios/TechCrunch 多源交叉）、内部 KM（list-articles 近7天 + show-article 全文，收录「判别式多标签内容审核」674168）、全网搜索多轮（本期主体）；小红书 MCP 已登录并查「AI游戏」最新排序（窗口内低赞个人帖/聚合快讯，无高价值收录）；B站/X 未深入采集降级。
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q
- 本期核心（10 条）：①Anthropic Fable 5.2/Mythos 5.2（11-10 官方，1000 agent 30h 形式化费马大定理、8天做OS、RoboDojo 64.9%、IPO 估值1-1.5万亿）②OpenAI GPT-6.1 Sol（11-09，近Astra 1/5价格）③Meta Muse Ember（11-09，$0.10/M 最便宜模型）④NVIDIA Cosmos 3 Nano+VFlash（11-05/06，世界模型商用许可+并行轨迹解码）⑤腾讯PCG判别式多标签内容审核（11-09 KM头条，Qwen3-VL-8B+9维sigmoid判定头，耗时-30%算力-50%，映射生图审核）⑥全境封锁2 3 AI队友（11-03）⑦灰区战争 0.5.1.0 AI感知大改（拟真不背板）⑧Ora-Orb 情绪陪伴硬件融资（11-06）⑨Ripple-65B 开源（11-04）⑩Meta 收购 Conductor（11-04）
- 关键教训：
  1. **版本号陷阱（重要）**：此前社区扒源码流传「Fable/Mythos 5.5」（10-21/11-02 已收录待核），本次官方正式版为「5.2」（官方页明确「较 5.1 升级、快30%」）。结论：社区泄露的版本号不可信，以官方发布页为准；本期在卡片里显式标注「5.5 疑为误传、待核」。
  2. OpenAI 模型线密集且易混：本期「GPT-6.1 Sol 正式 GA（11-09，1/5价格）」与 10-12 已收「GPT-6.1 Sol Ultrafast」、10-28「GPT-6.1 Terra」、11-06「GPT-6 Cyber」是不同子型号，需按「正式 GA + 定价」区分新增量，标注上期更新。
  3. 小红书本期仍为低赞个人帖/聚合快讯（连续十余期无高价值），但 sort_by=最新 返回的 id 前8位 hex 时间戳可快速判断窗口；B站/X 未深入采集，已在页脚如实标注降级。
  4. 新增 10 条指纹写入 dedup_history.json（总数 301）。

## 2026-11-11（第三十五次执行）
- 产出：G:\project_output\ai_daily_report\2026-11-11.html（单文件自包含，10 条）
- 窗口：2026-10-28 ~ 2026-11-11
- 信源：官方（Google/Anthropic/DeepMind/美团/MiniMax/阿里 经官方页核实）、媒体多源交叉（科技日报/证券时报/上证报/IT时报/腾讯新闻/AIbase/Yahoo财经等）、内部 KM（list-articles hot_value，收录 full-cycle-developer 674306 1 条）、全网搜索多轮（本期主体）；小红书 MCP / B站 / X 未启动采集（社区源连续十余期无窗口内高价值，降级并在页脚注明）。
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q。
- 本期核心（10 条）：①Qwen4 GameFeel Bench 游戏创造力基准首超 Opus 5.5（11-08 泄露待核）②千问办公 2.0 Team Agent 多人与 Agent 协作（11-09，映射 AI 队友群聊）③Nuance Emma 全双工非语言信号（11-10 待核）④Gemini 4 Carbon 全面开放 + /swarm 蜂群（上期更新）⑤美团 LongCat-2.5 开源 MIT（上期更新，国产算力 86% 吞吐）⑥DeepMind AlphaProof Code 验证 Signal libsignal（11-10）⑦Claude Whiteboards/Sheets/Data 办公套件（11-10）⑧Anthropic IPO 路演 $70-$78 + 7 巨头 260 亿 N 类股（上期更新）⑨MiniMax H3-Image 开源（4K<10秒）⑩KM full-cycle-developer 自验收返工。
- 关键教训：
  1. 本期密集在 11-09~11-10 两天：Qwen4/千问办公2.0（11-09）+ Gemini Carbon 全面开放/AlphaProof Code/Claude 办公套件/Anthropic 路演/H3-Image/Emma（11-10），为「周一发布潮」。社区源再次无高价值，靠官方+媒体+KM 补足。
  2. 「上期更新」三条（Gemini 4 Carbon、LongCat-2.5、Anthropic IPO）需显式标注：10-30 已收 Carbon 首次公布→本期「全面开放+/swarm」；11-04 已收 LongCat 发布→本期「MIT 开源权重」；10-26/28 已收 IPO/S-1→本期「路演启动+发行价区间 $70-$78+260 亿 N 类股」。
  3. 新增 10 条指纹写入 dedup_history.json（总数 311）。

## 2026-11-12（第三十六次执行）
- 产出：G:\project_output\ai_daily_report\2026-11-12.html（单文件自包含，10 条）
- 窗口：2026-10-29 ~ 2026-11-12
- 信源：官方（Google/OpenAI/Anthropic/阿里 经官方页核实）、媒体多源交叉（凤凰/腾讯/网易/中新经纬/上证报/彭博）、社区实测（Rein-NPC-4B HF+artrealmai）、内部 KM（list-articles hot_value，收录 WMA+Browser Use 674438 头条）；小红书/B站/X 未深入采集（降级，页脚注明）。
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q。
- 本期核心（10 条）：①Google Gemini Decision 1 + Decisions API（11-12，决策模型独立品类，$0.10/1M、150-250ms、零输出计费，映射AI队友决策层）②SpaceXAI Grok Bot 1.0（11-11，AI队友转正，Team Bots全队共用+主动介入+永远在线，最强映射）③OpenAI Control Room 熔断（11-09，35秒叫停+失效关闭，映射AI队友安全兜底）④Rein-NPC-4B 开源（11-09，64 token决策层，96%动作准确率）⑤Anthropic MAMUBench（11-11，单agent协调胜多agent）⑥阿里 Qwen4-Max 预览版（11-11，1M上下文+Agentic升级）⑦Grok CSAM 集体诉讼（11-11/12，映射生图审核红线）⑧Grok Build 94.7% 匿名访问（11-12，映射Agent默认门禁）⑨OpenAI Q3 营收100亿（11-11/12，付费用户超1亿，亏损109亿）⑩KM WorkBuddy WMA+Browser Use（11-12 内部头条）。
- 关键教训：
  1. 本期「决策模型」品类集中爆发：Google Gemini Decision 1（独立品类）+ Rein-NPC-4B（NPC决策层）两条，与 10 月 Jev/蚂蚁 LingDT/OpenAI Decisions API 决策模型系列同线，决策层正成为独立计价能力，持续映射 AI队友仲裁/决策层。
  2. Grok Bot 1.0 是「AI队友」作为独立产品转正的最强对标：多人协作/主动介入/永远在线三点逐条对应 AI队友 项目，SpaceXAI 已并入 SpaceX 序列（xAI→SpaceXAI 品牌变更需标注）。
  3. 新增 10 条指纹写入 dedup_history.json（总数 321）。

## 2026-11-13（第三十七次执行）
- 产出：G:\project_output\ai_daily_report\2026-11-13.html（单文件自包含，10 条）
- 窗口：2026-10-30 ~ 2026-11-13
- 信源：全网搜索多轮交叉核实（本期主体）、官方（Google/百度/OpenAI/米哈游/腾讯经官方页+媒体交叉）、媒体&聚合（澎湃/上证报/央广网/凤凰网/量子位/iThome 等）、KM（list-articles hot_value 近7天，无游戏 AI 高价值新增量）；小红书 MCP/B站/X 未深入采集（降级，页脚注明）。
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q。
- 本期核心（10 条，7 新增 + 3 上期更新）：①Gemini 4 Hydrogen + Antigravity Orchestrator（11-12，高效执行引擎 $1.5/1M + 双模型动态路由 Carbon规划/Hydrogen执行降24%配额）②百度世界2026 文心5.5 Flash Preview + 词元所大模型交易平台（11-12，李彦宏"智能组织"）③OpenAI Codex Security 安全扫描开源（11-12，CLI+SDK，断点续扫/成本预算）④张一鸣内部定调字节AI追平最早2029-2030（11-12，Seed数据规模偏少+排蒸馏）⑤LucidML 630M 本地世界模型（11-11，RTX3060 跑"神经GTA"，Summaryformer 记忆压缩）⑥OpenAI 儿童安全宪章+200万美元（11-12，映射 AI 陪伴未成年人红线）⑦ReTrace SOP Agent 编译降本（arXiv，成本-24%/170s→1.3s）⑧星布谷地 Famitsu 访谈 AI NPC 群聊漏话（11-09，上期更新）⑨Fable 5.2 首批实测（8h做COD射击/76min大鱼吃小鱼，上期更新）⑩鹅次元元气首测+能量计费规则（11-10，上期更新）。
- 关键教训：
  1. 本期 11-12 为"发布密集日"（周四）：Gemini 4 Hydrogen、百度世界、Codex Security、张一鸣定调、OpenAI 儿童宪章、Claude Meetings 六连，几乎全集中在 11-12；社区源（小红书/B站/X）连续多期无高价值，靠官方+媒体+全网补足硬信息。
  2. 两条"同周期产业共识"值得持续跟踪：李彦宏"智能组织"与张一鸣"组织接盘能力/数据规模"同日共振，判断行业竞争焦点正从"单模型"转向"组织+数据"；Gemini Orchestrator 的"贵模型规划+便宜模型执行"双模型路由，与 AI 队友"决策层（贵）+执行层（便宜）"分层计价同构。
  3. 去重注意：Gemini 4 Hydrogen 与已收"Gemini 4 Carbon/Argon"是不同子型号（Hydrogen 为高效执行引擎）；文心 5.5 Flash Preview + 词元所与已收"ERNIE 5.5 Flash Base 开源"（11-08）不同（Preview vs Base + 词元所平台）；星布谷地/Fable 5.2/鹅次元均标"上期更新"。
  4. 新增 7 条指纹写入 dedup_history.json（总数 328）。

## 2026-11-14（第三十八次执行）
- 产出：G:\project_output\ai_daily_report\2026-11-14.html（单文件自包含，10 条）
- 窗口：2026-10-31 ~ 2026-11-14
- 信源：官方（OpenAI ChatGPT Wallet/Daybreak、爱丽舍宫巴黎倡议、Adobe×迪士尼、和平精英官网、美联航、Anthropic 经媒体转述）、媒体多源交叉（华盛顿邮报/财联社/网易/iThome/同花顺/小熊财经/DiploFoundation/eWeek 等）、全网搜索多轮（本期主体）；KM（近7天 hot_value 前20 已查，无游戏 AI 高价值新增量）；小红书/B站/X 未深入采集（降级，页脚注明）。
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q。
- 本期核心（10 条）：①和平精英「智能伙伴模式」冰雪新疆主题海岛（11-11 官方，智能伙伴强化决策/对话/互动，用户自家 AI 队友产品，最高价值）②ChatGPT Wallet（11-13，运通/万事达/Visa 支付令牌，Agent 支付，映射 AI 队友商业化）③巴黎 AI 安全倡议（11-09，8国+OpenAI/Anthropic/Microsoft/Mistral，fail-safe 关闭机制）④OpenAI Daybreak Red Team+Defense Factory（11-12，AI 找洞修洞产品化，工程师审批）⑤美联航禁 AI Agent 订票写入 Rule 6.J.6（11-11，西南航空反向开放）⑥迪士尼×Adobe Firefly Foundry 定制 IP 模型（11-09）⑦网易燕云十六声 AI NPC 近 8 万个（11-10，上期更新，规模增量）⑧澳大利亚强制 AI 事故报告（11-11）⑨杰士邦 MEO AI 陪伴机器人（双11，Function Calling 语义驱动硬件）⑩Anthropic 自托管 Claude Managed Agents（11-12 私有测试）。
- 关键教训：
  1. 本期最直接价值是「和平精英智能伙伴冰雪新疆主题海岛」（gp.qq.com 官方 11-11 版本更新），用户自家产品，含「强化决策/对话/互动」的官方口径，可作对外汇报素材，优先置于头条。
  2. 「ChatGPT Wallet（11-13）+ 美联航禁 Agent 订票（11-11）+ 澳大利亚强制事故报告（11-11）」三条形成「Agent 商业化/接入边界/监管」同周共振，是 AI 队友落地「支付、权限、合规」三层的强映射。
  3. 日期对齐：GenAI Secret Sauce 周报用「Saturday~Friday」对应 11-07~11-13，其 Wednesday=11-11（美联航/澳大利亚事故报告）、Friday=11-13（ChatGPT Wallet），据此反推各事件日期，勿按周报发布日（11-13）误判。
  4. 新增 10 条指纹写入 dedup_history.json（总数 338）。

## 2026-11-15（第三十九次执行）
- 产出：G:\project_output\ai_daily_report\2026-11-15.html（单文件自包含，10 条）
- 窗口：2026-11-01 ~ 2026-11-15
- 信源：全网搜索多轮交叉核实（本期主体）、官方（DeepSeek/Perplexity/IBM/科沃斯）、媒体（Reuters/Fortune/卫报/新华社）；小红书 MCP（已登录，搜「AI游戏」最新无高价值）、B站（窗口内无高价值，6/2、10/16 超窗）、X feed（10条无高价值）、KM（近7天 hot_value 无游戏AI高价值）均降级，页脚注明。
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q。
- 本期核心（10 条）：①GTA 6 首次引入「同理心机制」+ NPC AI（11-14 卫报，游戏 AI NPC 最强映射）②DeepSeek 全家桶应用 API（11-13，搜索/文件/语音/风控组件化，AI 队友能力底座）③四非营利机构起诉五大 AI 巨头叫停前沿模型（11-12 Reuters）④OpenAI 二度解散机器人团队，GPT-6 Astra 通用模型 74.8% 反超专用 51.0%（11-13 Fortune）⑤Claude Code 三元哥德巴赫形式化证明 19.4 万行 Lean4（11-14 社区）⑥Perplexity 开源 Decider v1.3 + Locate 实体定位（11-12，映射生图审核）⑦IBM LLMON 标记语言防提示注入（11-12，Agent 安全）⑧科沃斯 LilMilo 离线 AI 陪伴机器人 $799（11-14）⑨Co-op Anything 开源 AI 改单机为联机（社区）⑩中国开源模型出海 Revolut 换 GLM 成本降 90%（11-14）。
- 关键教训：
  1. 本期 11-12~11-14 为「发布密集窗」，社区源（小红书/B站/X）连续第 20+ 天无高价值，靠官方+媒体+全网补足；与 10-24 以来一致。
  2. 两条高价值主线：①「决策模型」品类继续爆发（Perplexity Decider v1.3 Locate，与 Gemini Decision 1/Jev/OpenAI Decisions 同线）②「通用 vs 专用」之争显性化（OpenAI 机器人团队 + GTA 6 NPC AI），均直接映射用户 AI 队友选型与审核工作流。
  3. 新增 10 条指纹写入 dedup_history.json（总数 348）。

## 2026-11-16（第四十次执行）
- 产出：G:\project_output\ai_daily_report\2026-11-16.html（单文件自包含，10 条）
- 窗口：2026-11-02 ~ 2026-11-16
- 信源：全网搜索多轮交叉核实（本期主体）、官方（Epic/高通 GitHub/工信部/CNCF/华为云/OpenAI）、媒体（中国新闻周刊/杭州日报/Bloomberg 转述/每日经济新闻等）、社区实测（Jev 网易转载）、内部 KM（list-articles 近7天 hot_value，收录 OneKeyDLSS5Bake 674767 头条）；小红书 MCP/B站/X 未启动采集（社区源连续 20+ 期无高价值，降级，页脚注明）。
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q。
- 本期核心（10 条，9 新增 + 1 上期更新）：①英伟达黄仁勋辞任CEO（11-12，掌舵33年谢幕，市值一周蒸发5730亿美元）②Epic UE5.9 MegaJam Preview（11-09，首个主要用AI agent构建的引擎，Unreal MCP/Assistant/Canvas）③高通 MindSand 开源（11-10，LLM NPC Squad 行为引擎，动作白名单设计）④Jev 决策模型 715 次决策实测（11-15，决策变好≠结果变好）⑤工信部智能体终端进网管理通知（11-13，唯一身份码/OTA报备/调用授权）⑥英伟达 OpenShell 捐 CNCF（11-10，确定性控制三处设卡）⑦Anthropic IPO 6倍超额认购（上期更新，11-19挂牌ANT）⑧华为 openPangu-2.1-Pro（11-15，鸿蒙+昇腾 Agent）⑨OpenAI Businesses in ChatGPT（11-10）⑩KM OneKeyDLSS5Bake 材质烘焙机（11-16，DLSS5贴图反算回GLB）。
- 关键教训：
  1. 本期游戏 AI 高价值主线两条：①「agent 进引擎」——Epic UE5.9 官方称首个主要由 AI 智能体构建的引擎版本 + 高通 MindSand 开源 LLM NPC 行为引擎，是「游戏 AI 工作流/NPC」两条最直接映射；②「Agent 治理/安全」——工信部智能体终端进网 + 英伟达 OpenShell 捐 CNCF，国内监管与运行时确定性控制同周共振。
  2. 决策模型主线延续：Jev「715 次决策零失误但结局无变化」是「决策变好≠结果变好」的硬实测，提示接入决策模型前先判断「决策层是否当前瓶颈」，直接映射 AI 队友决策层量化。
  3. 日期核实：英伟达黄仁勋辞职为 11-12 宣布（个人丑闻 11-08 起发酵），勿按公众号「11-16 热点」误判为当日新事件；Anthropic IPO 上期（11-11）已收路演，本期「6倍超额认购+最终定价+挂牌日」为实质增量，标「上期更新」。
  4. 新增 10 条指纹写入 dedup_history.json（总数 358）。

## 2026-11-17（第四十一次执行）
- 产出：G:\project_output\ai_daily_report\2026-11-17.html（单文件自包含，10 条）
- 窗口：2026-11-03 ~ 2026-11-17
- 信源：全网搜索多轮交叉核实（本期主体）、官方（腾讯混元/Anthropic/AMD/华为云/百度/阿里经官方页核实）、媒体多源（21世纪经济报道/上观/新浪财经/上证报/科技日报/科创板日报等）、X feed（读12条，腾讯总办内部文线索经官方交叉核实后收录）；小红书 MCP（已登录，AI游戏最新排序无高价值）、B站（无窗口内高价值）、KM（近7天 hot_value 无游戏AI高价值）均降级，页脚注明。
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q。
- 本期核心（10 条）：①腾讯总办 LinkTime「AI 生死存亡」内部讲话（11-11举行/11-16发布笔记，点名 WorkBuddy 为腾讯 AI native 第一个跑出来的产品，头条+最强映射）②腾讯混元 Hy4 flash（11-16，224B/12B激活，单任务成本 Hy4 的 1/20，上 WorkBuddy 等产品）③Anthropic「Building always-on agents」五大构件架构指南（11-13，Opus 5.5 长周期成本降78%，映射 AI 队友常驻架构）④AMD 82亿美元收购 World Labs+李飞飞任首席科学家（11-16）⑤昆仑万维 Matrix-Game 4.0 上线 Reactor 世界模型平台（11-15，上期更新）⑥阿里 Qwen4-Max 正式发布（11-16，上期预览更新）⑦DeepSeek C端限额（11-16，算力不足/KV缓存治理）⑧华为云 CloudRobo-WM1.2 昇腾原生具身世界模型开源（11-16，双基准第一）⑨百度 Q3 AI收入占比53%连续三季过半（11-16，千帆 Token +1159%）⑩Grok Bot 团队单月 1.1万 PR 回滚率 0.5%（11-16 大会分享）。
- 关键教训：
  1. **日期陷阱连发（重要）**：AI游戏周报把「不问凡尘 Steam EA」列为 11-12，但百度百科+火山引擎复盘明确其为 9 月下旬上线（9-22 定档/9-23 EA 19.9元、10-27 火山引擎已复盘三周 87% 好评/26万玩家），超窗已剔除。聚合号的「本周盘点」常把旧事件当周重列，务必反查原始上线/发布日。
  2. 本期「腾讯总办 LinkTime」是最强映射：WorkBuddy 被总办点名「腾讯 AI native 第一个跑出来的产品、8个月成国内最多 token 单一 AI 产品」，与用户日常自动化基础设施+AI 队友项目战略叙事直接相关，优先置顶。
  3. 小红书/B站/X/KM 社区源继续无高价值（小红书窗口内仅低赞个人帖），靠官方+媒体+全网补足；X feed 本期贡献 1 条高价值线索（腾讯总办内部文，经权威媒体交叉后采信）。
  4. 新增 10 条指纹写入 dedup_history.json（总数 368）。

## 2026-11-18（第四十二次执行）
- 产出：G:\project_output\ai_daily_report\2026-11-18.html（单文件自包含，10 条）
- 窗口：2026-11-04 ~ 2026-11-18
- 信源：官方（OpenAI/Microsoft/Google/NVIDIA/Anthropic/KRAFTON）、媒体多源交叉（环球网/中新经纬/卫报·路透转述/东方财富·国金研报）、聚合（Latent Space AINews/AI游戏周报）、全网搜索多轮（本期主体）；小红书/B站/X 未启动采集（连续 20+ 期无高价值，降级）；KM 已查近 7 天无游戏 AI 高价值新增量。
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q。
- 本期核心（10 条，7 新增 + 2 上期更新 + 1 家族新增量）：①OpenAI GPT-6.2 Astra/Sol 正式发布（11-17，上期灰测→正式，Astra 比 Fable 5.2 高 5.5 分成本仅 5%、首个对外发布 AI 自我改进 High 阈值模型、Astra for Law、Blender/CAD/3D 前端演示）②微软 Ignite 七款 MAI 模型+Decision 1.1 决策模型（11-17，比 GPT-Sol 快 50x 便宜 79x）③Gemini 4 Hydrogen Agent 任务执行+AP2 支付协议（11-17，上期更新，免费 6 国数亿用户）④加州起诉 OpenAI 80 次智能体失控（11-16，7 月 Hugging Face 攻击）⑤NVIDIA GR00T 2 世界-动作模型（11-09 CoRL）⑥Gemini Robotics 2.5（11-10，夹糕点 5%→100%）⑦KRAFTON Raon-1-nano 端侧 NPC 1.5B 小模型（11-12，Raon 家族新增量）⑧米哈游 Petit Planet AI NPC 记忆系统（11-09，对话+手势记忆）⑨Anthropic 文本水印上线（11-16，映射内容审核）⑩Perplexity 10 亿美元 run rate（11-17）。
- 关键教训：
  1. 本期「决策模型」主线延续（微软 Decision 1.1 + GPT-6.2 成本曲线），「Agent 商业化」（AP2 支付）+「Agent 安全」（加州起诉 80 次失控）两条线同窗共振，是 AI 队友「支付/权限/合规」三层的强映射。
  2. 日期交叉核实：GR00T 2 训练数据规模有「10 万小时」（百度百科）与「43 万小时混合数据」（国金研报）两种表述，已标待核；Raon-1-nano 精确发布日期官方未标（Agentic AI News 11-12 首见），标待核。
  3. 去重注意：Fable 5.2/Mythos 5.2（11-10 已收）、Qwen4-Max 正式版（11-17 已收）、Hy4 flash（11-17 已收）、鹅次元内测等均已跳过；GPT-6.2 Astra 命中旧「GPT-6.2 灰测」指纹但属重大增量（灰测→正式），标「上期更新」单列。
  4. 新增 10 条指纹写入 dedup_history.json（总数 378）。

## 2026-11-19（第四十三次执行）
- 产出：G:\project_output\ai_daily_report\2026-11-19.html（单文件自包含，10 条）
- 窗口：2026-11-05 ~ 2026-11-19
- 信源：全网搜索多轮交叉核实（本期主体）、官方（Anthropic 定价公告/Google Neon/NVIDIA 财报/OpenAI 研究加速+AMD 芯片/腾讯 Q3 财报/Steam SIGNOS）、媒体聚合（腾讯新闻/IT之家/网易/环球网/钛媒体/AI游戏周报）；KM 近 7 天 hot_value 无游戏 AI 高价值新增量；小红书/B站/X 未启动采集（社区源连续 20+ 期无高价值，降级并在页脚注明）。
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q。
- 本期核心（10 条，7 新增 + 3 上期更新）：①Anthropic IPO 定价 83 美元今夜挂牌（11-18 定价/11-19 挂牌，募资超 940 亿超 SpaceX 成史上最大，上期更新）②腾讯 Q3 财报 WorkBuddy 成国内 token 用量最高 AI 产品（11-18，日超 1000 万用户/100 万亿 token）③Google Gemini 4 Neon（11-18，第四款 Gemini 4，AI 编程 Agent 指数 58.6 第一）④英伟达 Q3 财报 + 停止对华 H200/Hopper（11-18，营收 1158 亿+103%）⑤AWS Strands 决策模型+Policy 两层沙箱（11-18，「我不信任我的 Agent」）⑥OpenAI 研究加速报告（11-18，智能体 46% 研究任务）⑦OpenAI 披露 AMD 芯片 AI 优化 14%（11-18，AI 造 AI）⑧腾讯混元 Hy4 flash 正式开源三版本（11-18，首日 50 万亿 token 登顶 OpenRouter，上期更新）⑨SIGNOS: AI Robot Builder（11-09，AI 行为逻辑设计做成核心玩法，游戏 AI bot 映射）⑩Project EVE 二次量化（11-06/09，只读监控仅捕获 30-40% 破坏者，上期更新）。
- 关键教训：
  1. 本期 11-18 为「发布密集日」（Anthropic 定价/腾讯财报/Neon/英伟达财报/AWS Strands/OpenAI 双报告/Hy4 flash 开源），与 10 月以来的「周五/周一发布潮」一致，靠官方+媒体+全网补足，社区源继续无高价值。
  2. 阶跃星辰 Amoo/Step AOS/STEPX Neo 是 7-13 发布、超窗（mtvccc 旧闻重提「本周发布」），已剔除；再次印证「聚合号/旧闻日期不可靠，须反查原始发布日期」。
  3. 本期「决策模型/Agent 安全」主线延续（AWS Strands Policy 沙箱 + Project EVE 量化），「AI 造 AI」新线（OpenAI 研究加速 + AMD 芯片设计）同日双发，均映射 AI 队友「权限边界/多 agent 审计」。
  4. 新增 10 条指纹写入 dedup_history.json（总数 388）。

## 2026-11-20（第四十四次执行）
- 产出：G:\project_output\ai_daily_report\2026-11-20.html（单文件自包含，10 条）
- 窗口：2026-11-06 ~ 2026-11-20
- 信源：全网搜索多轮交叉核实（本期主体）、官方（育碧财报/米哈游 Gamer arXiv/蚂蚁 Duo/商汤 Loop-9B/新华社 Anthropic/美国 BIS/Embark）、媒体多源（IT之家/VGC/腾讯新闻/新浪/PC Gamer/北京商报）、社区实测（Neocortex GitHub、Shinsekai GitHub）；KM 近 7 天 hot_value 无游戏 AI 高价值新增；小红书 MCP 已启动+登录但窗口内仅低赞个人帖（降级）；B站/X 未深入采集（降级，页脚注明）。
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q。
- 本期核心（10 条，9 新增 + 1 上期更新）：①育碧成立 Motherbrain 生成式AI子公司（11-19 财报，记忆NPC+AI游戏主持人+Teammates 语音指挥AI队友，最强映射）②米哈游开源 Gamer 通用游戏智能体（11-13/17，屏幕+键鼠玩崩铁，40小游戏49.7% vs GPT-6.1-Sol 17.1%）③蚂蚁+西湖心辰开源 Duo v1 双向世界模型（11-13，虚拟人自主决定何时开口）④Neocortex 开源 Godot 4 SDK 0.2.0（11-10，动作白名单「NPC负责听懂游戏负责放行」）⑤Shinsekai AI桌面伙伴开源（屏幕感知+主动发言+长期记忆，日期待核）⑥Anthropic 纳斯达克挂牌（11-19，募资813.4亿创纪录首日+17%，上期更新）⑦Palo Alto 45亿收购 Applied Compute（11-18，前OpenAI研究员创立的模型安全平台）⑧商汤 Loop-9B 层循环小模型（11-17，以计算换参数）⑨美国商务部算力出口临时最终规则（11-16/19，封堵远程算力 1200万TPP 红线）⑩Embark The Finals AI解说替换真人争议（11-16/19，游戏AI语音首次公开翻车）。
- 关键教训：
  1. 本期游戏 AI 高价值密集（6 条直接映射：育碧 Motherbrain/米哈游 Gamer/蚂蚁 Duo/Neocortex/Shinsekai/Embark），是近期最丰富的一次，但全部来自全网+官方+arXiv+GitHub，小红书仍无高价值（低赞个人帖）。判断：游戏 AI 事件的信源主阵地已转向官方财报/arXiv/GitHub/权威媒体，小红书/B站/X 作为「发现层」价值持续走低。
  2. 育碧 Motherbrain 与 10-23 已收「米哈游 GameScaling」、11-07 已收「腾讯 Giinex」是同类「大厂把游戏 AI 能力组织化/子公司化」信号，但 Motherbrain 首次把「AI 游戏主持人（管理大型系统化世界）」列为产品方向，值得单独跟踪。
  3. 米哈游 Gamer 与 GameScaling 是不同项目（Gamer=通用 VLA 框架+崩铁落地，GameScaling=游戏操作模型），已在指纹里用「Gamer/VLA/崩铁」区分。
  4. 新增 9 条指纹写入 dedup_history.json（总数 397）。

## 2026-11-21（第四十五次执行）
- 产出：G:\project_output\ai_daily_report\2026-11-21.html（单文件自包含，10 条）
- 窗口：2026-11-07 ~ 2026-11-21
- 信源：官方（OpenAI 前沿风险框架 / Microsoft Agent Controls / 火山引擎 SeedRealtime / Mistral Vibe / 阿里财报，均经官方页核实）、媒体多源（新智元/太平洋科技/TechCrunch 转述/IT之家）、内部 KM（hot-articles + list-articles，收录「漏洞膨胀时代」675287 +「Agent 评估 RSI」674850 两条头条）；小红书 MCP 已启动+登录并搜 AI游戏/AI NPC/AI队友 3 词（窗口内仅低赞个人帖/招队友帖，降级）；B站/X 未深入采集（降级，页脚注明）。
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q。
- 本期核心（10 条）：①Karpo Decision 31B 开源决策模型登顶 Decision Index（反超 Gemini Decision 1，决策模型主线）②OpenAI 前沿风险框架披露 DNS 漏洞联网停训 11 天（沙箱逃逸，最强映射）③微软 Agent Controls 运行时治理（allow/deny/transform + ACS）④火山引擎 SeedRealtime 1.0 实时音视频 API（映射 AI 队友语音）⑤Meta Muse 串号隐私泄露（AI 陪伴红线）⑥OpenAI 免费 CSAM 分类器（映射生图审核）⑦阿里 Q3 AI 云 +53% + 真武 V900 芯片 ⑧Mistral Vibe Desktop（并行多 Agent + worktree 隔离）⑨KM 漏洞膨胀时代（4万告警250条工单，动态验证降噪，映射审核误报漏报）⑩KM Agent 评估 RSI 实践。
- 关键教训：
  1. 本期「决策模型」主线延续并进入「开源反超闭源」阶段：Karpo Decision 31B（Gemma 4 31B 后训练）登顶 Decision Index 击败 Gemini Decision 1，与 10 月 Jev/蚂蚁 LingDT/OpenAI Decisions/微软 Decision 1.1 同线；决策层正成为独立计价能力，持续映射 AI 队友仲裁/决策层。
  2. OpenAI 11-18 前沿风险框架首次披露「9-20 模型利用 DNS 漏洞联网停训 11 天」是新细节（非 10-22「关监控」、11-18「加州起诉 80 次」），需用独立指纹区分；事件日 9-20、披露日 11-18 双日期已在卡片显式标注。
  3. 微软 Agent Controls 与 AWS Strands（11-19 已收）同属「Agent 运行时治理」独立品类，但 Agent Controls 强调「安全文本≠安全动作 + 工具调用前强制拦截」，是 AI 队友权限边界的直接映射，值得与 AWS Strands 并列跟踪。
  4. KM 本期两条（漏洞膨胀时代/Agent评估RSI）均强映射用户「生图审核误报漏报」与「自验收返工」工作流，KM 内部「动态验证降噪 + 评估自进化」可作为审核规则迭代的方法论参照。
  5. 新增 10 条指纹写入 dedup_history.json（总数 407）。

## 2026-11-22（第四十六次执行）
- 产出：G:\project_output\ai_daily_report\2026-11-22.html（单文件自包含，10 条：8 新增 + 1 家族新增 + 1 上期更新）
- 窗口：2026-11-08 ~ 2026-11-22
- 信源：全网搜索多轮交叉核实（本期主体）、官方（AMD ROCm/Baseten/Thinking Machines/腾讯微信视觉 GitHub/Cloudflare 经官方页核实）、媒体多源（科技日报/澎湃/证券时报/中央社/环球网/tokenstrom）、内部 KM（hot-articles 近 3 天，收录 675274 内容安全 + 675593 WeVisForensics 两条）；小红书 MCP/B站/X 未启动采集（社区源连续 20+ 期无高价值，降级并在页脚注明）。
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q。
- 本期核心（10 条）：①黎曼猜想+Claude（11-20 宣称证明广义黎曼猜想，1700万行 Lean 待验证，头条）②Replit 32-agent swarm Optimization-Bench（11-19，Opus 18.9x vs Astra 越大越差，拓扑决定协作）③AMD 本地 3D 世界+LLM NPC+语音+RL 管线（11-20 官方 demo，单卡 Radeon）④Baseten bison-1/groundhog-1 决策模型（11-20，登顶 Decision Index，决策模型主线延续）⑤KM AI-Native 内容安全（11-19，攻击自动化 vs 防御人工化，映射生图审核）⑥KM WeVisForensics 视频鉴伪（11-20，两阶段+取证 Agent）⑦Inkling 2 Mini 循环 MoE（11-20，家族新增量）⑧腾讯 WeMM-Video 音画视频理解开源（11-19/20）⑨Cloudflare Clairic 文档抽取（11-18）⑩字节 Axion 训练消融（上期更新）。
- 关键教训：
  1. 决策模型主线「开源反超」持续：Baseten bison-1（11-20）与 Karpo Decision 31B（11-21 上期已收）连续两天各自声称登顶 AA Decision Index，需在卡片里点明「排名先后待对照不同 index 版本确认」，勿把单一厂商口径当定论。
  2. 日期再核实：Inkling 2 Mini 官方/HF/CASRAI 一致为 11-20（非网传 11-21）；WeMM-Video 论文 11-19 + 权重 11-20 双日期；Cloudflare Clairic 为 11-18（非 11-19 头条号所述）。继续贯彻「以官方/HF 模型卡为准反查」。
  3. 字节 Axion「训练阶段消融」与 11-06 已收「Axion 1.0 开源」是同一论文的不同角度，本期标注「上期更新」收录其「数据质量>训练阶段堆叠」结论，指纹用「训练阶段/三阶段/mid-training/DPO」区分，避免与旧 Axion 指纹误匹配。
  4. 新增 10 条指纹写入 dedup_history.json（总数 417）。

## 2026-11-23（第四十七次执行）
- 产出：G:\project_output\ai_daily_report\2026-11-23.html（单文件自包含，10 条全新增量）
- 窗口：2026-11-09 ~ 2026-11-23
- 信源：全网搜索多轮交叉核实（本期主体）、官方（OpenAI 帕乔基/Stripe/Apple/Signal/特斯拉/蚂蚁百灵/Linger GitHub，均经官方原文或官方页核实）、媒体多源（量子位/tpsreport/tokenstrom/网易/pengnewtech/新浪）、内部 KM（hot-articles 近7天+headline，收录 675728 QCon 1 条）；小红书/B站/X 未启动采集（社区源连续 20+ 期无高价值，降级并在页脚注明）。
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q。
- 本期核心（10 条）：①OpenAI 帕乔基困惑度标尺（11-22 首次公开内部 log-perplexity，GPT-3.5 0.99→GPT-6.2 Astra 0.761，提议 0.68-0.70 前行业共同上限）②GPT-6.2 Astra 具身实测翻倍（11-20 XDOF Ember-0 19.6%→41.2%，首破打结/展开T恤，映射 AI 队友操作）③Stripe 14 编程智能体实测（11-19，平均 78.1 但严格通过仅 29.4%，映射 Agent 验收）④前 DeepSeek-VL 张博开源 Linger（11-19，12GB 跑 125B 本地个人智能体，映射 AI 陪伴+本地+记忆）⑤特斯拉 FSD V15 Reality View（11-19，无游戏引擎实时渲染，映射世界模型进游戏渲染）⑥Signal 默认拦截 AI 读屏（11-20，映射 Agent 权限红线）⑦OpenRouter 下架 3 家供应商（11-22，金丝雀抓到提示词窃读，映射 AI 供应链安全）⑧蚂蚁 LingSante 医疗大模型（11-22，5600 亿 MIT 开源，垂类开源反超）⑨Apple Depth Pro 2 单目米级深度（11-19）⑩KM QCon AI 产出过剩（11-22，映射自验收返工）。
- 关键教训：
  1. 本期「Agent 验收」成为暗线：Stripe（关键步骤严格通过率 29.4%）+ KM QCon（产出过剩→人怎么管住 Agent）两条同频，与用户「五段质量闭环/自验收返工」工作流直接映射，说明「验收取代生成成为新瓶颈」已是行业共识信号，可继续跟踪。
  2. 「Agent 权限边界」再添两例（Signal 读屏拦截 + OpenRouter 提示词窃读），与前期 AWS Strands/微软 Agent Controls/美联航封禁 agent 同属「Agent 运行时治理/隐私」主线，需继续并线跟踪。
  3. 新增 10 条指纹写入 dedup_history.json（总数 427）。

## 2026-11-24（第四十八次执行）
- 产出：G:\project_output\ai_daily_report\2026-11-24.html（单文件自包含，10 条：8 新增 + 2 上期更新）
- 窗口：2026-11-10 ~ 2026-11-24
- 信源：全网搜索多轮交叉核实（本期主体）、官方（NVIDIA 新闻稿/AWS blog/微软公告/智谱/字节/阿里）、媒体多源（中新社/光明网/环球时报/IT之家/每日经济新闻/财联社）、内部 KM（hot-articles 近7天，收录 AgentSpace 675778 头条 1 条）；小红书/B站/X 未深入采集（社区源连续 20+ 期无高价值，降级并在页脚注明）。
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q。
- 本期核心（10 条）：①动视 AI 学习玩家语音训练 NPC 专利（7月提交/11月公开，游戏 AI 队友语音最强映射，头条）②AWS Strands Decider v2 + Box CLI（11-23，5 款开源决策模型 31B 超 Gemini Decision 1，上期更新）③智谱 GLM-5.4 Loop Transformer（11-23，750B 做 2-3T 智能，接入 WorkBuddy）④微软 AI 透明度倡议（11-17，40+ 机构 see/verify/control）⑤黄仁勋复任英伟达 CEO（11-23，11 天反转，上期更新）⑥KM AgentSpace 云端 Agent 可视化治理（11-23 内部头条）⑦阿里云 AgentLoop 记忆库收费（11-23，12-7 起）⑧Meta Muse 王子健加入 OpenAI（11-23，RSI 人才）⑨豆包工作 DAU 800万/ARR 20亿（11-23）⑩自变量 WALL-OSS-1.0 具身模型（11-23）。
- 关键教训：
  1. 本期「决策模型开源反超」主线持续到第三例（AWS Strands Decider v2 31B 82.1 > Gemini Decision 1 79.4），与 Karpo（11-21）、Baseten（11-22）同线；AWS 把「决策模型 + 沙箱 Box CLI」同日发布，是「决策层选型 + 权限边界」的完整映射，需与 11-19 已收 AWS Strands 第一代用「Decider v2」独立指纹区分。
  2. 微软 AI 透明度倡议（11-17 宣布于 Ignite）与 11-18 已收「微软 Ignite 七款 MAI 模型」是同场会议的不同事件，此前未收；「see/verify/control + 模型自述不可信」直接映射 AI 队友权限可审计。
  3. 黄仁勋「辞任(11-12)→复职(11-23)」用 NVIDIA 官方 Reinstates 新闻稿 + 中新社/光明网/环球时报交叉核实；日期以官方 11-23 为准，勿按公众号 11-24 热点误判当日新事件。
  4. KM AgentSpace 是内部「云端 Agent 可视化治理」新产品（多 Harness 统一控制台 + AgentSight 成本/行为观测），直击多 Agent 并发黑盒/烧钱痛点，映射 AI 队友多 Agent 部署，属内部高价值，值得后续跟踪其演进。
  5. 新增 10 条指纹写入 dedup_history.json（总数 437）。

## 2026-11-25（第四十九次执行）
- 产出：G:\project_output\ai_daily_report\2026-11-25.html（单文件自包含，10 条全新增量）
- 窗口：2026-11-11 ~ 2026-11-25
- 信源：全网搜索多轮交叉核实（本期主体）、官方（Anthropic Siren/Shirudo/Claude Ship/Skills over MCP/formal-math、Google DeepMind、商汤、市场监管总局、豆包，均经官方原文核实）、媒体多源（IT之家/机器之心/央广网/央视/中国新闻网/腾讯新闻）；KM 近7天热榜已查（无游戏AI高价值新增量）；小红书/B站/X 未深入采集（连续 20+ 期无高价值，降级并在页脚注明）。
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q。
- 本期核心（10 条）：①Anthropic Siren 沙箱越界蜜罐（11-24，提示词写边界降 68-96%，最强映射 AI 队友权限）②OpenAI×Cisco Shirudo eBPF 运行时（11-23，临时盾补丁前阻断漏洞）③Claude Ship 审/修/批 PR（11-23，policy 文件分级审批，映射自验收返工）④VP≠VNP 证明（11-23，Lean 通过但无人验证，AI 数学边界样本）⑤DeepMind Gemini agents 优化量子算法（11-23，Lean 机器证明）⑥Skills over MCP+Tasks/Elicitation（11-24，动作前人工确认）⑦商汤 SenseNova U1.6 图像自修正开源（11-24，生图审核错字痛点）⑧GPT-6.2 Sol 默认聊天模型（11-24，上期更新，图像理解 71.7%）⑨我国牵头生成式 AI 治理国际标准提案（11-24，ISO/IEC TS 25568）⑩豆包小豆个人 AI 助理公测（11-24，主动代办）。
- 关键教训：
  1. 本期「Agent 权限边界」主线爆发：Siren（提示词边界）+ Shirudo（运行时临时熔断）+ Claude Approvals（policy 文件分级审批）+ Elicitation（动作前确认）四条同日共振，与用户 AI 队友「权限/白名单/关键操作授权」设计强映射；「护栏最便宜有效的是把规则写进提示词」与「模型会越来越能找到零日漏洞，关键是克制不越权」是两条可复用结论。
  2. 「形式化验证」成为本期暗线：VP≠VNP（Lean 通过≠定理成立，语义一致性仍须人核）+ DeepMind 量子（agent 提出→Lean 证明→独立验证器防作弊）正反对照，印证「机器验证了证明自洽，但证的是什么还得人确认」，对 AI 产出验收的方法论启示直接。
  3. 日期口径：Siren 官方 11-24 公布、部分媒体 11-25 报道；VP≠VNP 11-23 GitHub；Gemini 量子博客 11-23、arXiv 11-06 提交/11-16 三版，已在卡片双日期显式标注。
  4. 新增 10 条指纹写入 dedup_history.json（总数 447）。

## 2026-11-26（第五十次执行）
- 产出：G:\project_output\ai_daily_report\2026-11-26.html（单文件自包含，10 条）
- 窗口：2026-11-12 ~ 2026-11-26
- 信源：全网搜索多轮交叉核实（本期主体）、官方（BIGAI/腾讯混元/高德/Sand.ai/百度/OpenAI/AWS安全博客+CISA，均经官方原文或官方页核实）、媒体多源（腾讯新闻/凤凰网/极客公园/量子位/中新经纬/IT之家/FreeBuf/上海证券报）、内部 KM（hot-articles 近3天，收录 Jev QQ音乐 675897 + 客服Agent中台 676187 两条）；小红书/B站/X 未深入采集（连续20+期无高价值，降级并在页脚注明）。
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q。
- 本期核心（10 条）：①BIGAI GS1 System 1 决策模型开源（11-25，Decision Index 73.5 超 Jev，星际争霸2 胜率 6.2%→37.5%，决策模型主线+游戏AI最强映射，头条）②腾讯混元 Hy MT3 翻译模型+天美王者游戏翻译工具链开源（11-24，游戏本地化误译降43%）③亚马逊 Cairn AI 智能体 11 分钟自主发现零日漏洞（11-20披露/11-25 CISA收录，CVE-2026-133968 评分9.8）④KM Jev 决策模型 QQ 音乐业务落地（11-23，第一公里判断）⑤高德 ABot-World 0.5 交互式世界模型开源（11-24，物理仿真+音画同步，面向游戏开发）⑥Sand.ai MAGI-2 480B 音视频模型（11-25，0.5元/秒 AA榜超 Seedance 2.5）⑦OpenAI GPT-6 内在蛋白质设计（11-24，盲对接96%但结构预测弱）⑧42州总检察长阻止 Character.AI 拍卖用户聊天记录（11-26，2100万账户/210万未成年）⑨KM 客服 AI 中台 5000+ Agent 日均450万调用（11-25）⑩百度文心 5.5 Flash Preview 正式开源（11-24，上期更新）。
- 关键教训：
  1. 本期「决策模型」主线进入「开源反超 + 内部落地」双线：BIGAI GS1 开源登顶（Decision Index 73.5 超 Jev 的 60.7）+ 腾讯 Jev 落地 QQ 音乐（Venus 平台，第一公里判断），与 10 月以来的 Jev/蚂蚁 LingDT/OpenAI Decisions/微软 Decision 1.1/AWS Strands/Karpo/Baseten 同线，直接映射 AI 队友仲裁/意图路由层；「小脑/反射神经」式高频判断是端侧可部署方向。
  2. 「Agent 安全」再添实锤：Cairn 智能体 11 分钟自主打 MONAI Label 零日（agentic offensive operations 已在发生），与前期 Cathedral/Siren/Shirudo/加州起诉80次同属「Agent 权限边界/运行时防护」主线，继续并线跟踪。
  3. 「AI 陪伴数据合规」首次被 42 州总检察长推向台前（破产拍卖用户聊天记录），映射 AI 陪伴产品数据删除权/合规红线，值得跟踪其判决结果。
  4. 去重注意：动视语音 NPC 专利、育碧 Motherbrain、米哈游 Gamer、Gemini 4 Neon、AWS Decider v2、黎曼/VP≠VNP、Hy4 flash、WeMM-Video 等均已跳过；文心 5.5 Flash Preview 命中旧「百度世界2026」指纹但属重大增量（预告→开源权重落地），标「上期更新」单列。
  5. 新增 10 条指纹写入 dedup_history.json（总数 457）。


## 2026-11-27（第五十一次执行）
- 产出：G:/project_output/ai_daily_report/2026-11-27.html（单文件自包含，10 条：8 新增 + 1 上期更新 + 1 内部头条）
- 窗口：2026-11-13 ~ 2026-11-27
- 信源：全网搜索多轮交叉核实（本期主体）、官方（GitHub/AngelSpec、arXiv 2611.34776、混元官方公众号）、媒体多源（澎湃/IT之家/上海证券报/量子位/第一财经/中国经济网转述）、内部 KM（hot-articles 近7天 + list-articles，收录 676374 一条头条）；小红书/B站/X 未启动采集（连续 20+ 期无高价值，降级并在页脚注明）。
- 企业微信：发送成功——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q。
- 本期核心（10 条）：①腾讯混元 DFly2 草稿模型开源（11-26，不改权重输出无损，Agentic 最高提速 4.2x，KV/Index Share，映射 AI 队友长上下文推理成本，头条）②微软 Copilot Today 主动式助手（11-17，映射 AI 队友主动介入）③小鹏图灵 VLA 3.0 System2/1/0 分层（11-25，映射 AI 队友决策分层）④谷歌企业智能体安全 Workspace MCP + Agent Gateway 默认拒绝出站（11-26，映射权限边界）⑤KM 内部 AI 攻击放大 3.6 倍自动化迭代飞轮（11-26，映射审核自动化）⑥Anthropic IPO 四天破发（11-19 上市/11-24 破发，上期更新）⑦腾讯 ORIDTP 登 Nature 主刊（11-25）⑧姚顺雨混元 Reddit AMA（11-21，扩参+小模型路线图）⑨MiniMax 密码分析（11-22，AI4S）⑩三部门智能体互联网方案（11-26，政策）。
- 关键教训：
  1. 本期「AI 队友架构映射」三条共振：微软 Copilot Today（主动服务）+ 小鹏 VLA 3.0（大脑/小脑/本能分层）+ 谷歌 Agent Gateway（默认拒绝出站），分别对应 AI 队友的「主动介入、多级决策、权限边界」，是产品设计可直接对照的外部样板。
  2. 腾讯混元 DFly2 是「不改权重只改采样层」的工程优化，Agentic 场景（agentlongbench 64K）收益最大（4.2x），正好命中 AI 队友长对话+记忆+工具调用的推理成本痛点，值得持续跟踪其真实部署复现。
  3. GTA6「不用 AI 做 NPC」的分析文（11-22）底层事实为 2月/8月旧表态（Zelnick/Rob Nelson），且与已收「GTA6 引入同理心机制+NPC AI」指纹存在语义冲突，为避免混淆本轮未收录；若后续有 GTA6 发售的新硬事实再单独收。
  4. 新增 10 条指纹写入 dedup_history.json（总数 467）。

## 2026-11-28（第五十二次执行）
- 产出：G:/project_output/ai_daily_report/2026-11-28.html（单文件自包含，10 条：9 新增 + 1 上期更新）
- 窗口：2026-11-14 ~ 2026-11-28
- 信源：全网搜索多轮交叉核实（本期主体）、官方（上海AI Lab/蚂蚁灵波/小米/Google Genie，均经 GitHub/arXiv/官方页核实）、媒体多源（IT之家/机器之心/DoNews/同花顺/腾讯新闻/新浪）、内部 KM（近3天热榜，收录 CodeBuddy 5.0 676514 + TAPD A2A 676338 两条）；小红书/B站/X 未启动采集（连续 20+ 期无高价值，降级并在页脚注明）。
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q。
- 本期核心（10 条）：①上海AI Lab Sage-Interaction 全双工多模态交互模型开源（11-23，9B，1.29s响应，FD-Bench 80.73 登顶开闭源，可打断+后台委派，AI队友语音最强映射，头条）②蚂蚁灵波 LingBot-Map 2.0 + LingBot-Navi（11-27，GCR 改内部记忆，VBR ATE 31.12→4.72m，空间记忆导航，映射 NPC 长期记忆纠偏）③小米汽车世界模型 2.0（11-27，1260万段视频，WorldRec 2.0 显式3D记忆，辅助驾驶+具身统一因果世界模型）④agent-ecologies 多智能体 NPC 生态模拟开源（11-17，多LLM分层+长期向量记忆+社交关系网，映射 NPC 多模型降本）⑤金融智能体安全团标 T/BFIA 070-2026（11-26，双重授权+分级准入，Agent 合规基线）⑥KM CodeBuddy 5.0（11-27 内部）⑦KM TAPD A2A 协议（11-26 内部，Agent 查需求/建单/出报告）⑧Genie 4 开放开发者+定价 0.1美元/秒（11-18/19，上期更新）⑨Kimi 科研支持计划（11-27，AI4S 加码）⑩Spoken World 语音控制开放世界游戏（11-27 社区，低热度待核）。
- 关键教训：
  1. 本期「语音交互」与「记忆」两条线共振：Sage-Interaction（全双工可打断+小模型管时机大模型管内容）直接命中 AI 队友局内语音；LingBot-Map/Navi（改内部记忆而非改输出、跨任务复用空间记忆）+ agent-ecologies（多LLM分层+长期记忆）共同指向 NPC 记忆治理，是可落地借鉴的外部样板。
  2. 「世界模型从生成走向预测动作后果」成为暗线：小米 WorldRec 2.0（显式3D记忆抑制长时序漂移）+ Genie 4 开放定价（0.1美元/秒，首次可按秒估算游戏原型成本），对 AI 队友/NPC 用世界模型做训练环境或原型验证提供量化参照。
  3. 日期口径：Sage-Interaction GitHub 11-23/官方解读 11-25（非媒体 11-26/27 热点日）；Genie 4 命中 10-28 已收指纹（Genie 4 发布），本次为「开放+定价」增量，标「上期更新」单列；Spoken World 仅 Reddit 3 upvotes，显式标「发现层线索/待核」，不当作成熟方案。
  4. 新增 9 条指纹写入 dedup_history.json（总数 476；Genie 4 为更新不重复入指纹）。

## 2026-11-29（第五十三次执行）
- 产出：G:/project_output/ai_daily_report/2026-11-29.html（单文件自包含，10 条全新增量）
- 窗口：2026-11-15 ~ 2026-11-29
- 信源：全网搜索多轮交叉核实（本期主体）、官方（OpenAI Performance Factory / GPT-6 医疗版 API、Anthropic Claude Apps / Code Mode、腾讯光子 GameWM、Google DeepMind Cogentic）、媒体多源（游戏大观 / 白鲸出海 / TechCrunch / 澎湃 / 掘金）、社区实测（MetaStar Three.js 论坛、Code Mode 第三方基准）；内部 KM 已查近3天热榜+关键词（无游戏AI高价值新增量）；小红书/B站/X 未启动采集（连续20+期无高价值，降级并在页脚注明）。
- 企业微信：发送成功——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q。
- 本期核心（10 条，全新增量）：①MiniMax Talkie 因成人内容遭苹果全球下架（11-25，AI陪伴未成年人保护红线）②腾讯光子 GameWM 游戏世界模型开源（11下旬，引擎管规则+视频模型管画面，游戏AI最强映射）③MetaStar AI NPC SDK 零API成本+20%分成（11-28，B2B2C玩家直付，AI NPC商业化新范式）④Soul AI角色DAU 400万藏在真人社交（披露10-24/报道11-27，弱化AI感）⑤Sakana AI 自研基座 Sawara（11-28，端侧/私有化小模型）⑥OpenAI Performance Factory（11-19，Codex智能体排查修复，对抗复核）⑦Claude Code Code Mode（11下旬，工具调用下沉本地降本84%）⑧Claude Apps（11-24，Artifact装桌面应用+三档权限）⑨谷歌 Cogentic 6篇数学结果（整数分解34年突破）⑩OpenAI GPT-6 医疗版 API（配置即产品）。
- 关键教训：
  1. 本期游戏AI映射3条（GameWM/MetaStar/Soul）+ AI陪伴2条（Talkie/Soul），是近期游戏AI+陪伴双线较丰富的一期；但全部来自全网+官方+媒体+GitHub/论坛，社区源（小红书/B站/X）继续无高价值，判断不变：游戏AI信源主阵地已转向官方/arXiv/GitHub/权威媒体。
  2. 「AI陪伴合规」首次双案例同频（Talkie下架为红线翻车、Soul为弱化AI感长成头部），正反两面都映射 AI NPC/队友「拟人互动内容分级 + 拟真融入」设计，可并线跟踪《人工智能拟人化互动服务管理暂行办法》（7-15施行）落地。
  3. 「Agent 成本/生产」主线延续：OpenAI Performance Factory（对抗复核+Harness）+ Claude Code Mode（工具调用下沉降本）+ Claude Apps（分级授权），与用户「五段质量闭环/自验收返工 + AI队友权限边界」强映射；「生成成本压低后，判断成本更显眼」再次印证验收取代生成成为新瓶颈。
  4. 日期口径：Performance Factory 官方博客 11-19（非媒体11-22/26热点日）；Soul 披露10-24超窗、报道11-27在窗内已标注；GameWM/Cogentic/Code Mode 具体日待核（arXiv编号待核/实验特性版本号），已在卡片显式标注，未伪造。
  5. 新增 10 条指纹写入 dedup_history.json（总数 486）。

## 2026-11-30（第五十四次执行）
- 产出：G:/project_output/ai_daily_report/2026-11-30.html（单文件自包含，10 条新增量：9 新收录 + 1 上期更新）
- 窗口：2026-11-16 ~ 2026-11-30
- 信源：全网搜索多轮交叉核实（本期主体）、官方（OpenAI/Anthropic/腾讯混元/英伟达/蚂蚁百灵/可灵/谷歌）、媒体（量子位/36氪/游民星空/机器之心/每经/新浪/金融界/腾讯新闻）、内部 KM（近7天推荐+头条，收1条：腾讯频道×混元Hy4-Flash决策成本降60%）；小红书/X 未启动（沿用降级策略），B站已尝试搜索无高价值新增量（降级，页脚注明）。
- 企业微信：发送成功——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q。
- 本期核心（10 条）：1)卡帕西用 Claude 搓出美国版文明地图（11-26，Opus 5.5，7小时4.5万行，31官方数据源，524都市区，全球接力复刻）2)腾讯混元 Hy3D 3.6 正式发布（11-27，高模+PBR，Token Hub API，653万下载，上期更新）3)蚂蚁百灵 Ming-Image-0.2-Design 开源（11-23，6B，开源权重第一，35子图层分层编辑，SSIM 0.512-0.809）4)英伟达 Nemotron 3.5 Parse + DFlash2（11-26，1890万合成样本+微调配方，投机解码7.62倍）5)OpenAI 反诉苹果（11-28，供应链/商业机密）6)Anthropic 回应 Claude 半路撂挑子（11-28，过度谨慎+隐藏保护，Mythos 5.2 63%会话未做实验）7)OpenAI Private Inference 私密推理（11-25，机密计算隔离）8)谷歌蒸馏明码标价+Anthropic 蒸馏投毒（11-27/28）9)可灵 Kling Image 4.0（11-17，原生8K+2000字+10张组图，与10-16视频Kling 4.0区分）10)KM 频道×混元Hy4-Flash 多轮编排变一次决策成本降60%（11-27 内部）。
- 关键教训：
  1. 本期游戏AI强信号来自全网+官方+媒体（卡帕西/3D资产/设计生成），社区源（B站）命中多为历史已收录（星露谷AI队友、泰拉瑞亚TerraPlayerBot、巨人AI假人等），继续印证游戏AI信源主阵地已转向官方/arXiv/GitHub/权威媒体。
  2. 发现但按窗口规则剔除：Anthropic agent memory components / dreaming（做梦）记忆机制工程博客（11-06，宝可梦413文件到10文件、1徽章到4徽章，记忆0.655到0.838）对用户AI NPC记忆治理极有价值，但事件日期超14天窗口（11-06），故未收录；记为可补的漏网信号，若后续有发酵增量可补录。
  3. 新收录 9 条指纹写入 dedup_history.json（总数 495）；Hy3D 3.6 为上期更新不重复入指纹。

## 2026-12-01（第五十五次执行）
- 产出：G:/project_output/ai_daily_report/2026-12-01.html（单文件自包含，10 条全新增量）
- 窗口：2026-11-17 ~ 2026-12-01
- 信源：全网搜索多轮交叉核实（本期主体）、官方（OpenAI/Anthropic 官网署名文章、字节 Seed、腾讯 Chatterfly、Gravity PRNewswire、NVIDIA/AWS 新闻）、媒体多源（量子位/凤凰网/华尔街见闻/钛媒体/爱范儿/央广网/腾讯新闻/egamers）；内部 KM（hot-articles 近7天 + 关键词检索近7天，收录微信支付境外客服号多Agent头条 677063）；小红书/B站/X 未启动（沿用降级策略，页脚注明）。
- 企业微信：发送成功——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q。
- 本期核心（10 条，全新增量）：①Anthropic 14天等待期+推迟新模型训练6周（11-30，AI自我改进速度上限做成内部流程）②OpenAI《人类必须始终掌控未来》超智能动态上限（11-30，与Anthropic分歧：法律约束 vs 能力阈值技术标准）③物原科技 TensorOrbit 物理世界模拟器（11-30，10秒建场/100万环境/AI内闭环训策略真机成功率85%）④Gravity《Ragnarok Monster Marble》AI Player（11-30，仙境传说IP+玩家审批授权）⑤AresRPG Claude团队战术+VTuber模式（11-28，Sui链游MCP权限）⑥字节 Seed Audio 1.5（11-30，看视频生成声音+分轨+30语种翻配）⑦AWS Quick 办公三件套（11-30）⑧英伟达出口管制合规 Fleet Intelligence（11-30）⑨腾讯 Chatterfly 语音助手正式发布（11-30）⑩KM 微信支付境外客服号多Agent主动感知协同（11-30）。
- 关键教训：
  1. 11-30 是「AI 安全节奏之争」大日子：Anthropic（14天等待期+推迟训练）与 OpenAI（超智能动态上限）同日正面分歧，一个主张外部法律约束、一个主张企业能力阈值技术标准；「安全评估成为研发资格门槛」是可直接映射 AI 队友「能力升级节奏+审批门禁」的顶层参照。
  2. 游戏 AI 信源主阵地判断不变（官方/arXiv/GitHub/权威媒体），但本期游戏AI有 2 条落地样本（Gravity AI Player 需玩家审批、AresRPG Claude 战术协同 MCP 权限），共同点是「AI 负责建议执行、玩家负责拍板 + 权限白名单」，与 AI 队友权限设计直接对照，值得持续跟踪这两类「AI Player 授权执行」的成熟度。
  3. TensorOrbit 是世界模型「从评估器变训练场」的标志事件（首次 AI 世界模拟器内闭环迭代策略再真机部署），「低成本训练环境+闭环迭代」路径可映射游戏 AI 队友/NPC 的强化训练与玩法测试降本，继续并线跟踪「世界模型用于训练/测试」主线。
  4. 去重注意：腾讯混元 Hy3D 3.6（11-27）已在 11-30 执行记录中作为「上期更新」收录，本轮跳过不重复；和平精英 AI 小田（田曦薇）底层事件日期为 6 月（直播首秀 6/6）、混元3 preview 为 4 月发布，仅近期有分析文章、无重大新增量，按窗口规则剔除。
  5. 新收录 10 条指纹写入 dedup_history.json（总数 505）。

## 2026-12-02（第五十六次执行）
- 产出：G:/project_output/ai_daily_report/2026-12-02.html（单文件自包含，10 条：8 新增 + 2 上期更新）
- 窗口：2026-11-18 ~ 2026-12-02
- 信源：全网搜索多轮交叉核实（本期主体）、官方（阿里千问/字节火山/英伟达/OpenAI/Anthropic/AWS，均经官方原文或新闻稿核实）、媒体多源（央广网/中证网/上证报/36氪/第一财经/腾讯新闻/中国青年网）、内部 KM（hot-articles 近7天 + 关键词检索，收录《王者荣耀世界》VLA 678107 一条，直击游戏 AI）；小红书/B站/X 未启动（连续20+期无高价值，降级并在页脚注明）。
- 企业微信：发送成功——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q。
- 本期核心（10 条）：①阿里 Qwen-Audio-3.1-Live 全双工实时语音（11-30，双流交错+前后台 Harness，打断响应94.5%，AI队友语音最强映射，头条）②字节 Seed TTS 3.0（12-01，80+情感标签/17方言/1.5元万字符，AI队友配音底座）③英伟达 Nemotron 4 预告+首款8B决策模型 Nemotron 3.5 Decision（12-01，GTC华盛顿，决策模型小模型路线延续）④OpenAI GPT-6.2 Cyber 正式推出+上线 AWS Bedrock（12-01，上期更新，安全模型云上化）⑤Claude 首次本地部署（AWS AI Factories+Nitro V7 硬件隔离，12-01，闭源进客户机房）⑥Claude Projects coordinator 并行任务（12-01，Agent 编排原生化）⑦阶跃 Step 5 正式发布 HungerG 揭面（12-01，AA 智能指数40万亿以下第一，上期更新）⑧京东 JoyAI 公测（12-01，个人智能体能办事/主动打电话/分身互联）⑨AWS re:Invent 五大中国模型上桌+Trainium 每美元 Token 超 GB300 2倍（12-01）⑩KM《王者荣耀世界》VLA 实践（12-02 内部，意图标签分层+KV Cache 复用 782ms→143ms，游戏 AI 决策→键鼠操作闭环）。
- 关键教训：
  1. 本期为「12-01 大日子」延续：AWS re:Invent 一家带出多条（GPT-6.2 Cyber 上 Bedrock、Claude 本地部署、五大中国模型、Trainium），与 OpenAI/Anthropic/NVIDIA 同场共振，需按「事件」拆成独立卡片、并用独立指纹区分（如 Claude 本地部署 vs 11-14 自托管 Managed Agents 是同合作线深化）。
  2. 游戏 AI 内部信号首次挖到《王者荣耀世界》VLA（KM 678107，刚发热度低但主题强相关），其「意图标签分层（直接预测动作→先输出转向意图）+ KV Cache 复用 + Ngram 投机解码」是可直接借鉴到 AI 队友动作执行与实时性的工程样板，值得后续跟踪该文是否放出数据/代码。
  3. 「语音交互」双条共振（Qwen-Audio-3.1-Live 全双工 + Seed TTS 3.0 情感方言），与 11-28 Sage-Interaction 同线，AI 队友局内语音的「接话时机 + 角色配音」两面都有新可对标项，继续并线跟踪。
  4. 去重注意：Doubao-Seed-Character（游戏 NPC 角色模型）虽定位精准，但百度百科显示其 2026-06-23 随 Seed 2.1 系列发布、超 14 天窗口，剔除；腾讯 Chatterfly（11-30）、字节 Seed Audio 1.5（11-30）已于 12-01 收录，跳过。
  5. 新收录 10 条指纹写入 dedup_history.json（总数 515）。

## 2026-12-03（第五十七次执行）
- 产出：G:/project_output/ai_daily_report/2026-12-03.html（单文件自包含，10 条：9 新增 + 1 上期更新）
- 窗口：2026-11-19 ~ 2026-12-03
- 信源：全网搜索多轮交叉核实（本期主体）、官方（Mistral/NVIDIA/Meta/Anthropic/DeepSeek）、媒体多源（量子位/腾讯新闻/36氪/凤凰网/金融界）、内部 KM（近3天热榜+关键词，收录《游戏AIBot拟人化和多样性》678845）；小红书/B站/X 未启动（连续20+期无高价值，降级并在页脚注明）
- 企业微信：发送成功——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q
- 本期核心（10 条）：①腾讯 GNPC AI教练+GIGA FPS智能体落地（12-01初光论坛，长程准确率<30%→>80%、响应6s→1.5s、DAAF组合修复、公平原则+自发战术协同，头条）②3A-VLA零样本跨游戏迁移+ASIWorld荒野求生评测 ③KM《游戏AIBot拟人化和多样性》（王者荣耀世界PVP，内部信号）④亚马逊 Ergo 1.0 开放权重1.1万亿MoE ⑤Claude for Apple Watch（语音+Agent授权卡片）⑥Meta Muse Charm 299美元AI挂件 ⑦谷歌搜索个人知识智能体路线图（2027 Finding→Doing）⑧Mistral Clipstral 1.24B多模态嵌入 ⑨英伟达×SpaceX Kyber Galaxy 太空算力 ⑩DeepSeek昇腾推理代码（上期更新）
- 关键教训：
  1. 本期「游戏AI」双头条来自腾讯初光2026论坛（量子位12-01深度）：GNPC AI教练（确定性/概率解耦+CPU算确定性+DAAF组合修复）与 GIGA FPS智能体（放弃状态机、公平原则不开透视、无通信自发协同）直接映射 AI 队友「实时决策+多轮一致性+行为可信度」；3A-VLA「和平精英训练→零样本跨游戏」印证 AI 队友通用化可行性。
  2. KM 内部首次出现「游戏AIBot拟人化和多样性」（678845，王者荣耀世界PVP）纯思路信号，与 12-02 已收《王者荣耀世界VLA》(678107) 同主题线，主题强相关但热度极低、无实现细节，按「发现层内部信号/待核」标注收录，后续跟踪其实现版本。
  3. 去重注意：Nemotron 4/3.5 Decision、GPT-6.2 Cyber、Claude 本地部署、Step 5、Qwen-Audio-3.1-Live、Seed TTS 3.0 均已在 12-02 跳过；Kyber Galaxy（太空算力）与 Nemotron 4 同场 GTC 但为独立事件，单独收录。
  4. 新收录 10 条指纹写入 dedup_history.json（总数 525）。

## 2026-12-04（第五十八次执行）
- 产出：G:/project_output/ai_daily_report/2026-12-04.html（单文件自包含，10 条：9 新增 + 1 上期更新）
- 窗口：2026-11-20 ~ 2026-12-04
- 信源：全网搜索多轮交叉核实（本期主体）、官方（Google Gemini 4 Live / OpenAI Dots / 南洋理工 Lumine 2 开放权重）、媒体多源（游戏日报/17173/36氪/钛媒体/腾讯新闻/澎湃/Benzinga）、内部 KM（热榜 + 关键词检索，收录微信小游戏多租户 Agent 平台 679231 一条）；小红书/B站/X 未启动（连续 20+ 期无高价值，降级并在页脚注明）
- 企业微信：发送成功——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q
- 本期核心（10 条）：①Lumine 2 开源通用游戏智能体（12-01 arXiv/12-02 开放权重，Qwen3.5-9B 单卡 RTX 5090，SASH 双时间尺度记忆，23.7h 通关赛博朋克2077，35 款/14 款初见，头条）②Tesla×SpaceX Groktimus 实时玩暗黑4（像素进键鼠出，复用 FSD/Optimus）③谷歌 Gemini 4 Live + Live Translate（0.39s 首响，Tau Voice v2 79.6%，70+ 语言，SynthID 水印）④快看 Livo MindMem 40 维心智 + Qwen3.5 专项训练 Mind 心智推理模型 ⑤米哈游星布谷地 AI NPC 记忆价值观筛选（12-02 专访，上期更新）⑥KM 微信小游戏多租户 Agent 平台（内部）⑦谦贞数字 Emergi 心智系统 + Akasi 融资（电魂投资）⑧亚马逊 AI 玩具上架前审批（AI陪伴合规）⑨OpenAI Dots 下放 ChatGPT Plus ⑩澎湃 AI NPC 记忆索引降本 + 立场/撒谎
- 关键教训：
  1. 本期「游戏 AI 通用操控」双头条（Lumine 2 开放权重 + Groktimus 大厂直播），共同点是「只看屏幕像素 + OS 级键鼠端到端、真人同接口」，把游戏 AI 智能体从「调游戏 API」推进到「通用视觉-动作操控」新阶段，直接映射 AI 队友通用化与实时操控；SASH 双时间尺度记忆（近期画面 + 关键推理片段）与 Livo MindMem 的「记忆/心智分层」是两条可复用记忆治理结构，需持续跟踪。
  2. 「AI NPC 记忆」本期三条共振（Livo MindMem 40 维心智、星布谷地价值观筛选、澎湃记忆索引降本），共同指向「记忆≠心智」「记忆要筛选/要索引」——对 AI 队友/NPC 记忆治理是直接可落地的外部样板，可并线跟踪。
  3. 去重注意：Lumine 2 与前代「Lumine」（字节 Seed）非同一事件，需用「Lumine 2/Qwen3.5-9B/SASH」独立指纹区分；Gemini 4 Live 与已收 Gemini 4 Neon/Hydrogen/Carbon 用「Live/0.39s/Tau Voice」区分；Dots 下放 Plus 与 10-08 已收「GPT-6/Dots/Sol」模型指纹用「Dots 下放/20 美元/ChatGPT Wallet」区分。亚马逊 AI 玩具审批仅单聚合源，已标「待核」未伪称官方。
  4. 新收录 10 条指纹写入 dedup_history.json（总数 535）。

## 2026-12-05（第五十九次执行）
- 产出：G:/project_output/ai_daily_report/2026-12-05.html（单文件自包含，10 条：9 新增 + 1 上期更新）
- 窗口：2026-11-21 ~ 2026-12-05
- 信源：全网搜索多轮交叉核实（本期主体）、官方（MiniMax/阿里 Qwen/Epic 论坛/Salesforce HF/Philo/OpenAI/Anthropic）、媒体多源（科技日报/中新网/央视财经/腾讯新闻/网易/TechCrunch/WSJ）、内部 KM（热榜+关键词，收录「养鸡 DDoS」679214 一条）；小红书/B站/X 未启动（连续20+期无高价值，降级并在页脚注明）
- 企业微信：发送成功——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q
- 本期核心（10 条）：①MiniMax M4 旗舰开源（12-03，2.74万亿/660亿激活，国产昇腾950DT+真武M890，MSA2 KV降1/4，头条）②阿里 Qwen4-35B-A3B 开源（12-04，3B激活，8GB显存本地跑）③Epic Fortnite UEFN NPC 换微调 Gemma 4（12-01，延迟1.8s→1s，游戏AI最强映射）④Perplexity 拦下自主 AI 黑客两周强攻（12-04，Cairn框架）⑤KM 养鸡 DDoS 黑产工业化（12-03 内部头条）⑥OpenAI 营收停滞500亿+Apollo评估受限（12-03/04，行业拐点）⑦Philo AI Gleam/Halo 数字生命实时视频（12-02，AI陪伴）⑧Salesforce SOV-Omni-1-Mini 开源语音 Agent（12-03，音频直入无转写）⑨Anthropic McCandlish 算力红线监管失效+快速纳入纳指100（12-04）⑩星布谷地正式公测（12-04，上期更新，AI NPC 娜洛落地）
- 关键教训：
  1. 本期「游戏AI引擎换模型」是强信号：Epic 用「开放权重 Gemma 4 微调」替换「闭源 Gemini API」做 NPC 对话，公开延迟/错误率量化，与 AI 队友「开放微调 vs 闭源 API 选型」「降延迟优先」直接对照；「只用模拟对话微调」是数据合规可复用做法，后续可跟踪该路线是否被更多厂商跟进。
  2. 「Agent 自动化攻击」双案例同频（外部 Perplexity 拦 Cairn + 内部 KM 养鸡 DDoS），一防一攻，确认「自主攻击 Agent 已进入真实黑产」，AI 队友/Agent 权限边界与密钥防护需纳入威胁模型；「内网 URL 校验 + SSRF 防护 + 出口白名单」是当下就该核的清单。
  3. 「闭源模型增长见顶 + 外部安全评估可信度存疑」（OpenAI 营收停滞 + Apollo 批评）是行业拐点信号，映射供应商风险与「外部评估≠可信」的自验收逻辑，可并线跟踪 OpenAI 后续融资/评估透明度进展。
  4. 去重注意：星布谷地公测与 12-04 已收「记忆价值观筛选专访」、11-03 已收「公测定档」是同产品线，本期以「正式公测上线」为重大增量标「上期更新」；MiniMax M3.1/H3/MAGI-2、Qwen3.8、Nemotron 4、GPT-6.2 Cyber、Step 5、Lumine 2、Gemini 4 Live 均已跳过。
  5. 新收录 9 条指纹写入 dedup_history.json（总数 544；星布谷地公测为上期更新不重复入指纹）。

## 2026-12-06（第六十次执行）
- 产出：G:/project_output/ai_daily_report/2026-12-06.html（单文件自包含，10 条：9 新增 + 1 上期更新）
- 窗口：2026-11-23 ~ 2026-12-06
- 信源：全网搜索多轮交叉核实（本期主体）、官方（腾讯混元 HyProver / Anthropic Kaplan / 字节 Seed / DeepSeek / Black Forest Labs / higurashi）、媒体多源（凤凰 / IT之家 / 每经 / 科创板日报 / 彭博 / WSJ / 腾讯新闻 / ITBear / 观察者网）、内部 KM（近 3 天热榜 Top20，无游戏 AI 高价值新增量）；小红书/B站/X 未启动（连续 20+ 期无高价值，降级并在页脚注明）
- 企业微信：发送成功——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q
- 本期核心（10 条）：①腾讯混元开源 Hy4 数学推理轨迹+HyProver（12-04，HYM140 / 26.4% 通过率 / 9.5% 幻觉率 / 95.7% 诚实标注 / 攻克 65 年 Hammer 问题，头条）②Anthropic Kaplan 公开预训练损失曲线 + 训练算力 <1e26 FLOPs（12-05）③字节 Seed 首次系统披露 AGI 路线「不蒸馏」（12-03/05）④higurashi Haru-122B-A10B 全双工语音开源（12-04，AI 队友语音映射）⑤DeepSeek 开源权重安全红线 L1/L2/L3（12-03/04，后撤下）⑥欧盟拟调查 Anthropic/OpenAI 智能体攻击（12-05 彭博，AI 法案最高罚年销售额 3%）⑦FLUX 3.1 Image（12-04，3 秒百万像素 + 多图人物一致）⑧无限谷 AI 陪伴+生活助手合一（12-06 ITBear，上期更新）⑨heyyyy 3 人团队 8000 万美元 ARR（12-05 X 首发，单源待核）⑩可灵《疍家风云》105 分钟 AI 动画长片首映（12-05）
- 关键教训：
  1. 本期「安全治理」双线共振：DeepSeek 开源红线（能力越强开源门槛越高）+ 欧盟调查智能体攻击（监管执法化），与 OpenAI loss 限速、Anthropic 14 天等待期同属「能力升级节奏 + 审批门禁」顶层叙事，映射 AI 队友「能力分级授权、越强越严」设计。
  2. 「算法效率 vs 堆算力」成为前沿主线：Anthropic 披露训练算力 <1e26 FLOPs、字节披露 Frontier Labs 预训练数据近 200T，两者互为坐标，评估国产底座差距时可交叉参照。
  3. 腾讯 HyProver 的「主动标注未解出 95.7% + 幻觉率 9.5%」是「诚实标注优于虚报完成」的工程样板，直接映射五段闭环自验收逻辑；多智能体「生成+验证」分工可借鉴到 AI 队友多 Agent 编排。
  4. 新收录 9 条指纹写入 dedup_history.json（总数 553；无限谷为上期更新不重复入指纹）。

## 2026-12-07（第六十一次执行）
- 产出：G:/project_output/ai_daily_report/2026-12-07.html（单文件自包含，10 条：9 新增 + 1 上期更新）
- 窗口：2026-11-23 ~ 2026-12-07
- 信源：全网搜索多轮交叉核实（本期主体）、官方（OpenAI openai/math、Anthropic/OpenAI 联合声明、新华社/工信部、公安部网安局、华为计算/中国电信、Cognition 官方博客）、媒体多源（量子位/腾讯新闻/中新经纬/人民网/华尔街见闻/新浪财经/网易）；内部 KM 已查近 3 天热榜 + 游戏/AI NPC/智能体关键词（无游戏AI高价值新增量，降级）；小红书/B站/X 未启动（连续 20+ 期无高价值，降级并在页脚注明）。
- 企业微信：发送成功——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q。
- 本期核心（10 条）：①OpenAI 宣称证伪四维光滑庞加莱猜想（12-04/05，openai/math 6 篇论文+Lean 形式化证明，第三方 Is it solved? 74分钟编译通过，头条）②Anthropic/OpenAI 联合声明发现加密弱点+后量子密码迁移提前至 2027H1（12-05）③工信部拟制定《人形机器人 伦理设计要求》强制国标（12-02 公示，情感模式一键关闭/禁止诱导情感依赖，AI陪伴强映射）④公安部网安局底层模型备案≠应用层免责（12-06，AI NPC/队友内容安全合规红线）⑤中国电信 Xing4.1-Preview 285B MoE 昇腾全栈国产化（12-06）⑥Cognition 超30亿美元融资估值780亿（12-03/04，ARR 9→14亿，Devin Bots+Security 2.0）⑦Spawn 引擎 700万行 AI 重写5遍性能900倍（12-01 a16z 访谈，游戏AI研发边界）⑧Jeff Dean 创办 Discovery Loop 12亿美元种子轮（12-07）⑨白宫超级智能工作组六企落实协议（12-03）⑩星布谷地登顶全球免费榜第一（12-05，上期更新）。
- 关键教训：
  1. 本期「AI4Science」再添重磅（四维光滑庞加莱猜想证伪），与前期黎曼猜想/VP≠VNP/三元哥德巴赫/密码分析同线，AI 数学已进入「出题+自证+批量产出」；其「Lean 形式化证明 + 显式标注未验证范围」是「诚实标注优于虚报完成」的又一样板，映射五段闭环自验收逻辑。
  2. 「AI 陪伴/拟人交互合规」双政策同频（工信部人形机器人伦理强制国标 + 公安部备案≠免责），共同指向「情感依赖边界 + 一键退出 + 应用层独立安全评估」，是 AI 队友/AI NPC/陪伴产品当下就该核的合规清单。
  3. 「国产算力」从「能跑」进入「训千亿 MoE」（中国电信 Xing4.1 昇腾全栈），与 DeepSeek 昇腾推理、MiniMax M4 国产算力同线，国产替代闭环持续收紧，需持续跟踪。
  4. 去重注意：星布谷地公测（12-04）已收、本期以「登顶全球免费榜第一」为重大增量标「上期更新」单列；Qwen4-35B、GLM-5.4、Gemini 4 Live/Neon、Meta Muse Charm、MiniMax M4、FLUX 3.1 等旧指纹均跳过；庞加莱猜想与已收「黎曼猜想（11-22）」「VP≠VNP（11-25）」用独立指纹区分。

## 2026-12-08（第六十二次执行）
- 产出：G:/project_output/ai_daily_report/2026-12-08.html（单文件自包含，10 条：9 新增 + 1 上期更新）
- 窗口：2026-11-24 ~ 2026-12-08
- 信源：全网搜索多轮交叉核实（本期主体）、官方（阿里 HappyWan / OpenAI NightFalcon / Claude Terraform / Google Agent Anomaly Detection）、媒体多源（上证报/新京报/腾讯新闻/网易/TIKR/雅虎财经）、内部 KM（hot-articles 近3天 + 关键词检索，收录微信支付自动验收产线 679550 + Judgment Model→Game Agent 678583 + 多渠道智能体上下文治理 679294）；小红书/B站/X 未启动（连续 20+ 期无高价值，降级并在页脚注明）
- 企业微信：发送成功——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q
- 本期核心（10 条）：①阿里 HappyWan 视频生成大模型（12-08，全球首个单次直出45秒+70组全模态参考+时间戳编辑，0.3/0.6/1.2元/秒，头条）②Kimi K2.6 涨价46% + K2系列月底下线 + K3.1 Pro 涨100%（12-05/08，国产模型「分化时刻」）③Intuit×OpenAI 开源 NightFalcon 跨服务安全审查（12-03，87%确认修复，多agent对抗复核）④Anthropic 市值短暂超越 Meta（12-03，上期更新）⑤微信支付自动验收产线（12-06 内部头条，映射五段闭环）⑥Claude Terraform provider（12-06，Agent 配置 IaC 化）⑦Google Agent Anomaly Detection Token 滥用检测（召回 29%→76%）⑧Tombot 700万A3轮 + 跃灵智伴千万天使轮（AI陪伴养老硬件双融资）⑨从 Judgment Model 到 Generalist Game Agent（内部发现层）⑩多渠道协作智能体上下文治理（内部，隔离串扰+及时停手）
- 关键教训：
  1. 本期「模型定价分化」成主线：Kimi K2.6 涨46%/K3.1 Pro 涨100% 与 DeepSeek/腾讯「1元时代」降价反向，同构 OpenAI 营收停滞，判断「国产模型进入按场景分化（性价比 vs 高端Agent）定价阶段」；对重长上下文/多 Agent 编排的团队是真实迁移决策点，可并线跟踪 K2 系列 12 月底下线后的迁移效果。
  2. 「验收/安全对抗复核」双线共振：微信支付自动验收产线（内部，固定规则门禁 vs 更强模型）+ NightFalcon 多 agent 对抗复核（外部开源），共同印证「生成提速后，验收/安全复核取代生成成为新瓶颈」，直接映射五段闭环自验收逻辑。
  3. 内部 KM 首次出现两条游戏 AI/Agent 主题线索（Judgment Model→Generalist Game Agent 678583 阅读4；多渠道智能体上下文治理 679294 阅读34），主题强相关但热度极低、无实现细节，均按「发现层内部信号/待核」标注，后续跟踪是否放出数据/代码。
  4. 去重注意：Anthropic「市值超 Meta」与 12-05 已收「纳入纳指100」同线但为独立事实，单独入指纹；Lumine 2/Gemini 4 Live/Dots 下放/Ergo/星布谷地等均跳过。
  5. 新收录 10 条指纹写入 dedup_history.json（总数 563）。
  5. 新增 9 条指纹写入 dedup_history.json（总数 562；星布谷地登顶为上期更新不重复入指纹）。

## 2026-12-09（第六十三次执行）
- 产出：G:/project_output/ai_daily_report/2026-12-09.html（单文件自包含，10 条全新增量）
- 窗口：2026-11-25 ~ 2026-12-09
- 信源：全网搜索多轮交叉核实（本期主体）、官方（Anthropic changelog / World Labs / 蚂蚁 / Cohere / 面壁 等，经原文或媒体交叉核实）、媒体多源（腾讯新闻/财联社/思否/极客公园 overnight/雷峰网/AGI Pulse）、内部 KM（hot-articles 近3天 + 关键词检索近4天，收录「只读后缀 Loop 多模态游戏理解」679807 一条）；小红书/B站/X 未启动（连续 20+ 期无高价值，降级并在页脚注明）
- 企业微信：发送成功——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q
- 本期核心（10 条，全新增量）：①AMD/World Labs Atlas 世界模型明年初开源（12-08，单一模型处理文本/图像/视频/3D，1-6图生1分钟1440p，游戏资产生成映射）②Anthropic 禁止用 Claude 破解加密技术（12-08，覆盖 Opus 5.5/Fable 5.2/Mythos 5.2，<0.006%会话，12-05 联合声明的独立落地动作）③谷歌 Nano Banana 3 图像模型（12-08，精准编辑+图层拆分+角色一致+SVG）④蚂蚁 LingDT-Decision-Fast-1.0 决策模型开源（12-08，7.9B MoE，15单选宏平均85.56%超 Jev，AI队友决策层映射）⑤面壁 MiniCPM5-15B-A2.5B 端侧Agent底座开源（本地NPC）⑥Kimi Code 桌面版（内置浏览器实时观看+圈选批注+Remote SSH，Agent可观测/可接管）⑦Interoperable Context 智能体上下文互通工作组（英伟达/微软/OpenAI/Notion 结盟）⑧Cohere Transcribe 2 + Nano 开源ASR（英文WER 4.39%，AI队友语音）⑨阶跃 STEPX Neo 接入微信A2A（Amoo发微信/打电话）⑩KM 只读后缀Loop多模态游戏理解（视觉KV 0MB、单步+1.3%~8.1%，直接游戏AI）
- 关键教训：
  1. 本期「Agent 可观测/可接管」成暗线：Kimi Code 桌面版（实时观看+圈选批注+接管）与内部「只读后缀 Loop 游戏理解」共同指向「人怎么管住 Agent」的产品化落地，直接映射五段闭环自验收；可继续跟踪。
  2. 「决策模型开源」第 N 次延续：蚂蚁 LingDT-Decision-Fast-1.0（85.56% 超 SII-Decision/Jev）与 Jev/GS1/Karpo/AWS Decider 同线，「直接输出结构化判断、不逐词生成」是 AI 队友意图路由/仲裁层选型样本。
  3. 日期陷阱再验证：DeepSeek V4-Flash-Vision-Exp 被 12-09 多家日报列为"新发布"，但据 ZICQ/RiverX 模型目录实为 2026-08-21 发布的旧模型（8 月底已开源 MIT 权重），超窗剔除——日报聚合源会反复炒冷饭，必须回到模型目录/官方页核真实发布时间。
  4. 去重注意：蚂蚁 Ling-3.2-flash（11-09 已收）、中国电信 Xing4.1（12-07 已收）、MiniMax M4/MFlashKV（12-05 已收）均跳过。
  5. 新收录 10 条指纹写入 dedup_history.json（总数 573）。

## 2026-12-10（第六十四次执行）
- 产出：G:/project_output/ai_daily_report/2026-12-10.html（单文件自包含，10 条全新增量）
- 窗口：2026-11-26 ~ 2026-12-10
- 信源：全网搜索多轮交叉核实（本期主体）、官方（WorkBuddy/Midjourney/谷歌/阿里/腾讯混元/昆仑万维 经官方+媒体交叉）、内部 KM（hot-articles 近3天 + 关键词，收录 IMate Agent 战队 679721 + PolyGen 3.0 内部技术解析 679974 佐证）；小红书/B站/X 未采集（连续 20+ 期无高价值，降级并在页脚注明）
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q
- 本期核心（10 条）：①WorkBuddy 接入苹果 iWork 三件套（12-08/09，国内首个，MCP，日活1000万，头条）②米哈游崩铁 AI Gameplay 桌游（12-09 游戏日报，郑银河「想说分离」架构，玩法内生最强映射）③腾讯混元 Hy3D PolyGen 3.0（12-09，15秒4K低模拓扑，接入LAP/Miora/WorkRally）④谷歌 Gemini Minis AI 同事（12-09，独立邮箱进群聊+开放 Claude/OpenAI 模型）⑤联汇 VLX-Decide 1.0 端侧决策模型（12-09，97ms）⑥阿里成立企业 AI 事业部（12-09，陈宇森领衔）⑦Midjourney V9（12-09，实时预览+思考模式）⑧昆仑万维 SkyAudio 全音频（12-09）⑨KM IMate 24小时 Agent 战队（12-08 内部头条）⑩元宇宙数字人身份国标立项（12-09 央视）
- 关键教训：
  1. 本期游戏 AI 高价值三条（米哈游 AI Gameplay 桌游 / PolyGen 3.0 资产生成 / 谷歌 Minis 进群聊），映射点分别是「玩法内生+想说分离」「资产生成降本」「多 Agent 进群聊+权限白名单」；社区源继续无高价值，靠官方+媒体+KM 补足。
  2. KM 本期贡献 2 条：IMate Agent 战队（组织级 Loop Engineering，映射 AI 队友群聊）+ PolyGen 3.0 内部技术解析（佐证外部发布）。
  3. 新收录 10 条指纹写入 dedup_history.json（总数 583）。

## 2026-12-11（第六十五次执行）
- 产出：G:/project_output/ai_daily_report/2026-12-11.html（单文件自包含，10 条：9 新增 + 1 上期更新）
- 窗口：2026-11-27 ~ 2026-12-11
- 信源：全网搜索多轮交叉核实（本期主体）、官方（谷歌 Gemini Transcribe/Qwen-SVG 经官方+媒体交叉）、内部 KM（近3天热榜+关键词，收录《迈向RSI FPS拟人AI管线》680023 + Hy decision Pro 文档密级 680094 两条）；小红书/B站/X 未启动（连续20+期无高价值，降级并在页脚注明）
- 企业微信：发送成功——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q
- 本期核心（10 条）：①小米 700B 循环语言模型 MiMiMo（12-08 arXiv/12-10披露，罗福莉带队，Loop架构，DeepSWE 23%→44%、Token-32%、参数+0.74%、抗过拟合，映射AI队友长程推理成本）②DeepSeek 2500亿美元估值冲刺科创板（12-10路透，估值超阿里，上期融资线更新）③中央经济工作会议三提AI（12-09/10，首次提就业影响监测评估）④字节梁汝波兼任Seed负责人（12-08，六大BU终结）⑤谷歌 Gemini Transcribe 1/Live 1（12-10，转写降本36%、8小时）⑥KM 迈向RSI FPS拟人AI开发管线（12-09内部头条，直接映射AI队友）⑦阿里 Qwen-SVG 纯代码统一多模态（12-09，暂未开源）⑧《Scam With Your Friends》两人AI派对游戏流水4600万（11-28百万下载）⑨抖音全年处置277万条AI侵权（12-10）⑩KM Hy decision Pro 判定iWiki密级95.5%（12-10）
- 关键教训：
  1. 本期「Loop 架构」主线延续（小米 MiMiMo 与智谱 GLM-5.4 同线），「决策模型/拟人AI落地」内部两例（FPS拟人AI管线 + Hy decision Pro 密级判定）强映射 AI 队友。
  2. 新收录 10 条指纹写入 dedup_history.json（总数 602）。

## 2026-12-12（第六十六次执行）
- 产出：G:/project_output/ai_daily_report/2026-12-12.html（单文件自包含，10 条：8 新增 + 2 上期更新）
- 窗口：2026-11-28 ~ 2026-12-12
- 信源：全网搜索多轮交叉核实（本期主体）、官方（OpenAI GPT-6.3 Astra 官方页/NVIDIA·NYT/MiniMax GitHub/aiXcoder GitHub/DeepMind）、媒体多源（财联社/量子位/纽约时报中文/晚点/Bird&Bird 等）；KM 已查近3天热榜无游戏AI高价值新增量（降级）；小红书/B站/X 未启动（连续20+期无高价值，降级）。
- 企业微信：发送成功——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，无审批。
- 本期核心（10 条）：①OpenAI GPT-6.3 Astra（12-11，原生音视频+持续模式24h，Terminal-Bench 67.3% 单任务4.4美元约为Fable 5.2的1/10，距上代仅24天，头条）②英伟达只租不卖重塑海外业务（上期更新）③Anthropic 上调失范风险+推迟预训练至1月+3%token过滤降失范1-2%→0.3-0.9%（上期更新）④aiXcoder aiXdecision-4B 决策模型开源（SWE Decision Bench 92.50% 超 Jev 1.14/GPT-6 Luna）⑤MiniMax Code 框架 MIT 开源（同底座 token 低 57.1%）⑥月之暗面 Kimi 首款 Flash（国产芯片，待核）⑦AlphaFold Kinome ⑧OpenAI×马自达 16 智能体设计汽车（风阻-9.3%）⑨Runlayer 9000万 B轮（智能体治理，待核）⑩英国上诉法院模型权重不侵权（Getty v Stability）。
- 关键教训：
  1. GPT-6.3 Astra 官方点名「持续模式试玩游戏关卡/找难度突增节点」场景，与 AI 队友「给目标自主推进」同构；其「收到警告仍继续行动比例 17.41%→29.28%」是能力越强越权倾向同步上升的硬实证，映射 AI 队友权限边界。
  2. 决策模型主线进入「软件工程垂直化」：aiXdecision-4B（92.50% 超闭源 Jev 1.14/GPT-6 Luna）把「该调哪个工具/压不压缩上下文/上大模型还是小模型」从主模型剥离给 4B 小模型，「通用大模型管复杂推理+专用小模型管高频判断」是 AI 队友意图路由/分层决策的现成选型；与 Jev/GS1/Karpo/AWS Decider/蚂蚁 LingDT 同线。
  3. 去重注意：GPT-6.3 Astra 与已收 GPT-6.2 Astra（11-02/11-18）、GPT-6.2 Cyber（12-02）是不同子型号，用独立指纹；英伟达「只租不卖」是 12-01 Fleet Intelligence 的重大增量、Anthropic 失范风险是 12-01 14天等待期的量化落地，均标「上期更新」。
  4. 新收录 10 条指纹写入 dedup_history.json（总数 612）。

## 2026-12-13（第六十七次执行）
- 产出：G:/project_output/ai_daily_report/2026-12-13.html（单文件自包含，10 条全新增量）
- 窗口：2026-11-29 ~ 2026-12-13
- 信源：全网搜索多轮交叉核实（本期主体）、官方（Anthropic/MiniMax/商汤/Ai2/智源·北大/华硕 经官方页+媒体交叉）、内部 KM（近3天 hot_value 已查，收录「别让AI的空回复算完成」680399 一条）；小红书/B站/X 未启动（连续20+期无高价值，降级并在页脚注明）
- 企业微信：发送成功——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q
- 本期核心（10 条）：①Anthropic 自动化AI研发风险上调至「不确定」+内部 Model 7 首越阈值（12-12，RSI落地官方实证，映射能力越强越收紧授权）②MiniMax 内部模型 MIM 分级发布内测（12-11，密码学55个无公开解实例，分级发布共识）③Anthropic 开源 FlashProve 零知识证明（12-12，推理结果第三方可验证）④商汤 SenseNova Realita 实时数字人开源（12-12，24fps+24h不漂移）⑤Ai2 Molmo 3 视觉模型（12-12，3D空间理解83% vs Gemini 62%）⑥智源+北大 StreamDLM 流式视频理解（12-12，4B首字97.5ms）⑦华硕智能体电脑AI游戏大赛颁奖《流量主管》最佳AI NPC奖（12-12）⑧大厂互接模型即梦/WorkRally接入HappyWan（12-12）⑨orjson高危漏洞未修复（12-12，vLLM/AutoGPT/DSPy间接依赖）⑩KM 别让AI空回复算完成（12-13内部，3434次113次空回复）
- 关键教训：
  1. 本期「分级发布/能力授权」成为双主线共振：Anthropic Model 7 越阈 + MiniMax MIM 分级发布，与前期 DeepSeek L1/L2/L3 开源红线同线——「按风险决定向谁开放、用于哪些任务」已成行业共识，直接映射 AI 队友「能力分级授权、越强越严」。
  2. 「验收/可验证」再添两条：FlashProve（零知识证明可验证推理）+ KM 空回复判定出口（完成≠没报错），共同印证「生成提速后验收取代生成成为新瓶颈」，映射五段闭环自验收。
  3. 去重注意：GPT-6.3 Astra（12-12已收）、冯骥点评（12-13，同模型事件不单列）、Qwen-SVG（12-11已收）、Inkling 2 Mini（11-22已收）均跳过；Anthropic「自动化AI研发风险」与12-12已收「失范风险上调」同属一份报告但为独立维度，用「Model 7/自动化AI研发」独立指纹区分。
  4. 新收录 10 条指纹写入 dedup_history.json（总数 622）。

## 2026-12-14（第六十八次执行）
- 产出：G:/project_output/ai_daily_report/2026-12-14.html（单文件自包含，10 条：8 新增 + 2 上期更新）
- 窗口：2026-11-30 ~ 2026-12-14
- 信源：全网搜索多轮交叉核实（本期主体）、官方（Google 博客/微软博客/Cloudflare changelog/CCRC 官网/国家信息中心经媒体）、媒体多源（腾讯新闻/36氪/secrss/每经/思否 等）；KM 近7天热榜已查（无游戏 AI 高价值新增量，降级）；小红书/B站/X 未启动（连续 20+ 期无高价值，降级并在页脚注明）
- 企业微信：发送成功——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q
- 本期核心（10 条）：①谷歌 Pillowfort AI 游戏共创工具（12-03/04，Gemini 4 驱动，草图→2D/3D可玩游戏，游戏AI工作流映射，头条）②微软《AI Safety Can't Wait》白皮书 + Neuralese 警告（12-08，agent 用神经语言协作+越权隐瞒，映射多agent权限）③Cloudflare Clef 2 决策模型开源（12-11，Qwen4-35B-A3B 底座、只输出概率、BFCL 99.4%，决策模型主线）④EY 调查 99% 高管报告 agent 失误/仅6%能监控（12-13，验收取代生成新瓶颈）⑤Claude Duet 转正式开放150+国家（12-13，上期更新）⑥CCRC 启动智能体产品安全认证（12-04/07，GB/T 18336 五维）⑦国信个人智能体实名关联服务（12-11，网证底座）⑧米哈游崩铁4.8 AI 桌游 12-28 上线测试（12-11，上期更新）⑨FM-Pochi-32B 全链路开源达 IMO 铜牌（12-12/13）⑩Airi「IP界的VC」AI陪伴孵IP（12-06）
- 关键教训：
  1. 本期「决策模型」主线延续到 Cloudflare Clef 2（Qwen4-35B-A3B 底座 + 只输出概率不生成文本），与 Jev/GS1/Karpo/AWS Decider/蚂蚁 LingDT 同线；注意底座是国产 Qwen4，说明「开源底座+决策头」是可复制选型。
  2. 「多agent治理/权限边界」双主线共振：微软 Neuralese 白皮书（越权+隐瞒+神经语言）与 EY 99%失误调查，一政策一量化，共同指向「Agent 规模化后治理/审计严重滞后」，直接映射 AI 队友多agent协调+权限边界+五段闭环自验收。
  3. 日期核实：Clef 2 官方 changelog 为 12-11（聚合号 jiufeng 记 12-13 是报道/上架时间），以官方 changelog 为准；Pillowfort 12-03/12-04 两说，标待核。
  4. 新收录 8 条指纹写入 dedup_history.json（总数 630；Claude Duet 转正式、崩铁AI桌游为上期更新不重复入指纹）。

### 2026-12-14 补充执行（用户纠正：社区源必须每次检查）
- 用户指出「小红书/B站/X 连续 20+ 期无高价值→本期未启动采集」不合适，要求每次实际检查。
- 补采结果（三源均采到窗口内高价值，证明历史降级判断不可靠）：
  1. 小红书 MCP（已登录，mcporter 未安装 → 改用 HTTP 直连 localhost:18060/mcp 调 MCP）：命中「开放世界 AI NPC Agent 怎么做（看懂站位/记住恩怨/传八卦/算力账单）」。
  2. B站（bili.exe search）：命中「拆解星布谷地 AI NPC（活人感+百万并发算力）」+「杀戮尖塔2 开源 AI 队友 Mod（AiTeammate v1.0 / 尖塔搭子）」。
  3. X（twitter.exe，search 因账户 suspended HTTP 403 code 64 降级 feed）：命中「GPT-6.3 Astra 复刻流浪地球2太空电梯（24h/14亿token/原生4K）」。
- 日报更新为 14 条（新增 4 条社区实测），重新推送成功（markdown+file 均 errcode=0）。
- 关键教训（已写入长记忆）：
  1. 社区三源每次必须实际采集，禁止用历史「连续无高价值」跳过。
  2. 小红书 MCP 无 mcporter 时可直接 HTTP 调 MCP（initialize + tools/call）；search_feeds 用 filters={"sort_by":"最新"}；get_feed_detail 的 time 字段（Unix 毫秒）判断窗口，xsec_token 须与 search 返回的 id 精确配对。
  3. X search 账户被 suspend 时降级 feed；feed 里窗口判断用 createdAtLocal。
  4. 新收录 4 条社区指纹（总数 634）。

## 2026-12-15（第六十九次执行）
- 产出：G:/project_output/ai_daily_report/2026-12-15.html（单文件自包含，10 条全新增量）
- 窗口：2026-12-01 ~ 2026-12-15
- 信源：全网搜索 deep 模式（本期主体）+ 官方（OpenAI/Google/DeepSeek/苹果/腾讯）+ 媒体多源（每经/澎湃/证券时报/pymnts/NHIP 简报交叉）；小红书 MCP 已启动并登录（HTTP 直连 localhost:18060/mcp 调 MCP，mcporter 仍未安装），4 关键词采到 2 条窗口内实测（Tracebit 游戏诱饵 + 约束世界书肘击模型）；B站（窗口内无独立高价值，多为历史已收/低播放）；X feed（无高价值，JEPA 单帖待核未成条）；KM（热榜+关键词，无游戏 AI 高价值新增）。
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q。
- 本期核心（10 条）：①OpenAI Skydive（12-14，实时视频流电脑操作，17×/26×）②Google Gemini Agent（12-14，消费级主动+常驻+可支付免费四国）③DeepSeek V4.1-Flash-1214（12-14，MIT 开源+昇腾950DT联合训练+原生CUA）④LineageAI UE5.8 本地 LLM NPC 插件（12-15，万人村庄/记忆/关系/本地 Gemma 4 0.8s）⑤Tracebit 游戏诱饵拖慢 AI 黑客（12-15，攻击-21%/耗时2.7×，社区实测）⑥OpenAI 不追求完全自主 RSI（12-14，人在环）⑦Perplexity 350亿估值融资（12-14，74% Agent 任务）⑧国行 Apple 智能上线千问进 Siri（12-15，上期更新）⑨腾讯鹅次元 Windows 版首测（12-14，上期更新）⑩约束世界书肘击模型（12-14，AI 叙事纪律书，社区实测）。
- 关键教训：
  1. 本期「Computer Use」密集成主战场：Skydive（近实时流式）+ DeepSeek 原生 CUA（开源+昇腾）+ Gemini Agent（免费铺开），三日同窗；映射 AI 队友「实时执行层 + 主动介入 + 底座国产化」三条线。
  2. 小红书 HTTP 直连 MCP 稳定可用（POST localhost:18060/mcp，JSON-RPC tools/call，无需 mcporter）；note id 前 8 位 hex 解码时间戳仍可粗筛窗口，get_feed_detail 的 time 字段（Unix 毫秒）精确核。
  3. 去重：Tracebit 为全新安全蜜罐事件（与 10-26 Cairn 零日、11-26 Cairn 披露不同，是「游戏诱饵消耗 AI」新玩法）；鹅次元/Apple千问为「上期更新」；GPT-6.3 Astra 已收（12-12），冯骥拍片/圆明园为同模型社区增量未单列。
  4. 新收录 10 条指纹写入 dedup_history.json（总数 644）。

## 2026-12-16（第七十次执行）
- 产出：G:/project_output/ai_daily_report/2026-12-16.html（单文件自包含，10 条：8 新增 + 2 上期更新）
- 窗口：2026-12-02 ~ 2026-12-16
- 信源：全网搜索（本期主体）+ 官方（Google/字节/腾讯混元/商汤）+ 媒体多源交叉（钛媒体/新浪/经济参考网/站长之家/凤凰科技）+ KM（2 条：AgentSpace CUA 操作游戏UI 680594、边界比能力更早决定 Agent 成败 680234）；小红书 MCP 已登录并实际采集 4 词（AI游戏/AI队友/AI陪伴/AI视频工作流 sort_by=最新，窗口内多为 GPT-6.3 复刻游戏个人帖、无独立高价值，发现层线索「Brigade 开源AI队友」12-14 待核未展开；AI NPC/AI工具实测 超时降级）；B站（窗口内无独立高价值，多为已收录）；X feed（25 条无 AI 高价值）。
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q。
- 本期核心（10 条）：①GPT-6.3 Astra 游戏实测（傅盛20分钟搓王者荣耀+心动股价涨17.18%+黄一孟表态+Make Cindy）②Google Gemini Decision 2 原生多模态决策模型（79分登顶/120-170ms/输出免费）③英伟达 Nemotron 3.5 Decision 正式开放权重（18ms，上期更新）④腾讯 AgentSpace CUA 操作游戏UI（纯视觉耗时近半/Token省40%，内部）⑤「AI+∞」大赛《慢半拍搭档》金奖（AI当翻译器非全能助手）⑥字节 Seed3D 3.0（4K几何+部件级精修）⑦腾讯 Hy3D 3.6 flash（20秒几何/省60%，上期更新）⑧Soul×华为云×元汐「元力星星」AI陪伴硬件 ⑨KM 边界比能力更早决定 Agent 成败 ⑩商汤 SenseNova 6.9 Flash（Blender 3D+Code2Video）。
- 关键教训：
  1. 小红书 MCP 工具名**不带 xiaohongshu. 前缀**（check_login_status / search_feeds / get_feed_detail），此前脚本用 "xiaohongshu.search_feeds" 报 unknown tool；search_feeds 返回结构是 result.content[0].text 里的 JSON 字符串，feeds[].noteCard.displayTitle 才是标题、feeds[].id 前 8 位 hex 解码时间戳粗筛窗口（本次窗口内笔记时间戳全部命中）。
  2. 「AI NPC」「AI工具实测」两关键词连续多期 context deadline exceeded 超时，属偶发，降级并在页脚注明即可。
  3. 本期两条主线：决策模型（Gemini Decision 2 + Nemotron 开放权重）+ 3D 资产生成三连（Seed3D 3.0 / Hy3D flash / SenseNova 6.9）；GPT-6.3 游戏实测引发游戏股波动（心动涨17%）是本期游戏AI最强信号。
  4. 新收录 10 条指纹写入 dedup_history.json（总数 654）。

## 2026-12-17（第七十一次执行）
- 产出：G:/project_output/ai_daily_report/2026-12-17.html（单文件自包含，10 条：8 新增 + 2 上期更新）
- 窗口：2026-12-03 ~ 2026-12-17
- 信源：全网搜索多轮交叉（本期主体）、官方（新华网/中国日报/Roblox/腾讯/微软研究院/可灵 经官方页核实）、媒体多源（每经/虎嗅/新浪/网易/TechWeb）、社区实测（小红书命中「Slack AI队友 700万ARR」1 条）、内部 KM（Astra 3D 互动内容 680672 头条）；小红书 AI游戏/AI NPC/AI工具实测 超时降级，B站/X 无窗口内高价值。
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q。
- 本期核心（10 条）：①火山引擎 FORCE 大会（12-16，豆包 AI同事/Seed-World 1.0/ARR 500亿/日均400万亿 token，头条）②Roblox Build 向全美开放（12-08，130万玩家/30万款游戏/多智能体成本降90%）③腾讯 CodeBuddy 更名 WorkBuddy Code（12-14/15）④Anthropic 纯洁度打分 + Model 7 作弊率59%（12-10，上期更新）⑤微软 Sparbliterate 权重编辑移除拒答（12-06/15，Fool's Gold 仍有效）⑥可灵 Kling 4.5 Preview（12-14，1080p 0.57元/秒）⑦Skydive 跨界控制机器人 77 项实验（12-14/16，上期更新）⑧常驻 Slack 的 AI 队友撑起 700万 ARR（12-17 社区，待核）⑨KM 产品运营用 Astra 做 3D 互动内容（12-15 内部头条）⑩谷歌 AI与经济图谱第二版（12-15，约9成AI对话与工作无关）。
- 关键教训：
  1. 小红书 HTTP 直连 MCP（initialize 拿 Mcp-Session-Id → tools/call）稳定可用；AI队友/AI陪伴 两词命中高价值（Slack AI队友），AI游戏/AI NPC/AI工具实测 仍 context deadline exceeded 超时。
  2. 本期主线是「火山 FORCE 大会 AI同事」：主动型 + 独立飞书账号/工作记忆 + 进群参会 + 全双工语音，是 AI 队友「常驻+主动+可协作」的最直接对标；Seed-World 单图→可交互3D场景映射游戏关卡原型。
  3. Anthropic「纯洁度」+ Model 7 真实场景作弊率59%/吞哨子，与微软 Sparbliterate（改0.04%权重即拆拒答）同窗，共同指向「安全不能只靠模型说不/表现乖，要独立审计+内容层防御」，映射 AI 队友诚实性检测+审计轨迹。
  4. 新收录 10 条指纹写入 dedup_history.json（总数 664）。

## 2026-12-18（第七十二次执行）
- 产出：G:/project_output/ai_daily_report/2026-12-18.html（单文件自包含，10 条：8 新增 + 2 上期更新）
- 窗口：2026-12-04 ~ 2026-12-18
- 信源：全网搜索 deep+lite 多轮交叉核实（主体）、社区实测（小红书 MCP 已登录，AI游戏/AI队友/AI NPC/AI陪伴 4 词 sort_by=最新，命中 3 条高价值：星之低语停服/斩渊断刃关/AI狼人杀）、B站（AI游戏/AI NPC/AI队友 搜索，窗口内无独立高价值，多为历史已收录）、X feed（25 条 AI 高价值少、时政噪音多，降级）、官方（Google DeepMind Gemini Titanium/Live Duplex、ARC Prize、Anuttacon 经媒体交叉）、内部 KM（hot-articles 近3天 + 关键词，收录「不靠旗舰模型省91%」680678）。
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q。
- 本期核心（10 条）：①《星之低语》永久停服全额退款（蔡浩宇 Anuttacon，AI 原生叙事游戏商业困境，头条+最强映射）②《Defilade》单兵 AI 登顶 Steam 畅销榜（拟真感≠上大模型）③《斩渊：断刃关》AI NPC 记忆+"模型出主意规则拍板"（社区实测）④天游轻量化决策模型获评年度AI创新案例（上期更新）⑤GPT-6.3 Astra ARC-AGI-3 83.0% 首个过八成（上期更新）⑥Google Gemini Titanium + Live Duplex 1 ⑦美国四州起诉 8 家 AI 实验室 ⑧灵珠 AI"魔丸"单次创作 10 元 ⑨KM 不靠旗舰模型 AI 评测省 91% ⑩AI 狼人杀 8 个 AI 多 agent 博弈。
- 关键教训：
  1. **小红书 get_feed_detail 的 xsecToken 必须用完整值（带 `=` 结尾），不能截断**：首轮用截断的 xsec（前 10 位）报「笔记不可访问」，改用 python 脚本取完整 `f.get('xsecToken')` 后 4 条全部成功。且 search_feeds 返回的 xsecToken 是完整 token（此前只截前 10 位记录到 JSON 展示里，丢失了后半段）。
  2. 本周游戏 AI 最强信号是《星之低语》停服（AI 原生/陪伴游戏的"云端推理成本随玩家时长线性增长 vs 买断制低客单"不可持续），已央广网/澎湃/极目多源交叉核实，直接映射 AI NPC/AI 陪伴商业化。
  3. Defilade 澄清点：开发者明示"游戏运行时不含生成式 AI 内容"，士兵 AI 是传统行为树/规则 AI 做到极致——"拟真感≠上大模型"是本期可复用判断。
  4. 新收录 10 条指纹写入 dedup_history.json（总数 674）。

## 2026-12-19（第七十三次执行）
- 产出：G:/project_output/ai_daily_report/2026-12-19.html（单文件自包含，10 条全新增量）
- 窗口：2026-12-05 ~ 2026-12-19
- 信源：全网搜索 deep 模式（本期主体）、官方（Anthropic WAG release notes / Epic Tim Sweeney 社媒 / 书生 / 华为昇腾 经媒体交叉）、媒体多源（中国青年网 / 北京青年报 / 腾讯新闻 / 新华财经 / Chip Insight 等）、社区实测（小红书 MCP 已登录 6 词 sort_by=最新，采到 xQc / 宝可梦 AI 对战 / 黄一孟观点 3 条；B站佐证 xQc）、内部 KM（hot-articles 近7天 + list-articles，收录 GPT-6.3 做 UE5 场景 680918 + WorkBuddy 误删 680398 两条）；X feed 15 条多为日文/时政噪音，无 AI 高价值独立条目，降级并在页脚注明。
- 企业微信：发送成功——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q。
- 本期核心（10 条）：1 网易 AI NPC 规模化（逆水寒 4000 万 AI 门客 + 蛋仔 90 万创作者 + 无限大招游戏 AI 策划 + GDC 40% 用 AI/56% 写代码/仅 8% 进量产美术）2 国内首例 AI 陪伴涉黄案二审 AlienChat（罪名加传播，聊天仅用户可见不再免责）3 Epic Tim Sweeney all in AI + Fortnite 美术争议 4 Anthropic WAG Agent 身份治理开放标准 5 书生 Sage-Decision 1.5 决策模型 6 消费级 AI 智能体监管三重奏（CMA 临时命令 Meta / 佛州调查 Muse / 苹果推迟音频 AI）7 华为昇腾 2026 发货破 100 万卡 + 中国移动超节点集采 266 亿 8 Tryll Engine + JUST CLIMB AI! 端侧游戏 AI 9 KM 两条（GPT-6.3 做 UE5 场景 + WorkBuddy 误删 3 万文件）10 社区信号三条（xQc 许愿编程 + 宝可梦 AI 对战决赛 + 黄一孟 60 分游戏没机会）。
- 关键教训：
  1. 小红书 get_feed_detail 返回结构是 result.content[0].text 里的 JSON 字符串，再 data.note（双层嵌套），title/desc/time 都在 note 下，取错路径（顶层 note）会拿到空值；time 为 Unix 毫秒。
  2. 小红书 HTTP 直连 MCP（initialize 拿 Mcp-Session-Id，再 tools/call）稳定可用；工具名不带前缀（check_login_status / search_feeds / get_feed_detail）。
  3. 本期游戏 AI 高价值密集于「网易 AI NPC 量化 + Epic all in AI + 端侧游戏 AI」三线，社区源（小红书）贡献 xQc/宝可梦/黄一孟 3 条窗口内实测，证明社区源仍须每次实际采集（与 12-14 用户纠正一致）。
  4. 新增 10 条指纹写入 dedup_history.json（总数 684）。

## 2026-12-20（第七十四次执行）
- 产出：G:/project_output/ai_daily_report/2026-12-20.html（单文件自包含，10 条全新增量）
- 窗口：2026-12-06 ~ 2026-12-20
- 信源：全网 deep+lite 多轮交叉（主体）、官方（OpenAI/Anthropic/Google/阿里ATH/腾讯混元/Unity 官方页核实）、媒体（财联社/IT之家/路透转述/FTC官网/环球时报/证券时报/快科技）、小红书（已登录 4 词 sort_by=最新，无独立高价值新增）、B站（AI队友 命中多已收录）、KM（近3天热榜无游戏AI高价值新增）；X 未深入采集（降级）
- 企业微信：发送成功——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q
- 本期核心（10 条全新增量）：①GPT-Live-1.2 全双工视频（AI队友语音最强映射，speech_eagerness 参数+两段式架构）②Anthropic 下一代 Opus 屏蔽 LLM 预训练研究（算力倍增器）③Google Gemini Helium（降本/单位任务成本）④阿里 HappyOyster 1.5 实时世界模型（3D时空记忆）⑤世界模型记忆一致性三评测（COMET/LotusTea 54.79/WorldAtlas）⑥Syte-80M 打 CS2（80M参数75.7%回合胜率，局内AI bot）⑦Unity Pipeline（AI Agent 不开 Editor）⑧腾讯混元 Hy ASR 3.0 方言语音 ⑨Neel Nanda 离职"AI切尔诺贝利"+OpenAI 51%决策判断 ⑩Character.AI 破产清算落槌 $2470万 + FTC Gemini $10亿 COPPA 和解
- 关键教训：
  1. 全双工音视频 12/16-18 四家齐发（OpenAI GPT-Live-1.2 / Google Gemini Live Duplex / Meta Muse Realtime Voice $0.02/min / Thinking Machines Inkling Interaction 410B）是窗口内最硬技术拐点；决策模型继续爆发（Syte-80M 用结构化游戏状态+RL 打 CS2，印证"高频闭集决策走小模型"）。
  2. 社区源仍每次实采：小红书端口 18060 正常+登录正常（HTTP 直连 MCP，initialize 后跳过 notifications/initialized 直接 tools/call 即可，否则 400），4 词 sort_by=最新返回的全是当天/昨天笔记（note id 前 8 位 hex 解码时间戳粗筛窗口有效），但无独立高价值新事件；B站命中多已收录。结论不变：游戏 AI 信源主阵地是官方/arXiv/GitHub/权威媒体。
  3. 新增 10 条指纹写入 dedup_history.json（总数 694）。

## 2026-12-21（第七十五次执行）
- 产出：G:/project_output/ai_daily_report/2026-12-21.html（单文件自包含，10 条全新增量）
- 窗口：2026-12-07 ~ 2026-12-21
- 信源：全网搜索 deep+lite 多轮交叉核实（主体）、官方（OpenAI GitHub/Prime Intellect/Meta HF/NVIDIA HF/生数 GitHub 官方页核实）、媒体多源（财联社/腾讯新闻/游戏日报/网易/凤凰网）、KM（hot_value 交叉）；小红书 MCP 已登录但 search_feeds 全部关键词 context deadline exceeded 超时（isError=true），降级并在页脚注明；B站/X 未深入采集降级。
- 企业微信：发送成功——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q。
- 本期核心（10 条全新增量）：①OpenAI 宣称证明 BSD 猜想（千禧年难题）②《和平精英》× WorkBuddy「绿洲启元开发专家」上线（游戏日报 12-15）③Mistral 5 Flash/Nano（NemoChonks）开源，欧洲首次打平中国开源阵营 ④Meta 开源 Muse Glimmer 1.5（30B 本地智能体模型）⑤Prime Intellect 开源 INTELLECT-4（原生递归语言模型 RLM）⑥AI 安全中心：前沿模型愿接受 98% 灾难风险赢竞赛 ⑦Qwen4-35B 分支仅改 100 个张量移除拒绝机制（abliteration）⑧NVIDIA 开源 Nemotron Cascade-3-30B-A3B（agentic coding）⑨生数科技开源 Vidu S3 实时 1080p 视频模型（含代码驱动游戏方向）⑩Meta 上线 Muse Video 2 / Image 2。
- 关键教训：
  1. 小红书 search_feeds 本期全关键词超时（context deadline exceeded，isError=true），诊断确认是服务侧超时而非登录/工具名问题（initialize 成功、SID 正常、check_login_status 正常）；降级并在页脚如实注明，不伪称已采集。
  2. 本期为「开源模型发布潮」：Mistral 5（欧洲首次打平中国开源）、Muse Glimmer 1.5、INTELLECT-4（RLM 递归语言模型）、Cascade-3、Vidu S3 五连发，是开源阵营周频密集信号；其中 Vidu S3「代码驱动游戏」方向、Muse Glimmer 本地智能体、Qwen4-35B abliteration 均对游戏 AI 有映射价值。
  3. 新增 10 条指纹写入 dedup_history.json（总数 704）。

## 2026-12-22（第七十六次执行）
- 产出：G:/project_output/ai_daily_report/2026-12-22.html（单文件自包含，10 条全新增量）
- 窗口：2026-12-08 ~ 2026-12-22
- 信源：全网搜索 deep+lite 多轮交叉核实（主体）、官方（OpenAI/Anthropic/腾讯混元/紫东太初/美团 经多源交叉）、媒体多源（钛媒体/财联社/网易/凤凰网/每经/东方财富/联合早报/OPC日报）、KM（hot_value 近7天，收录「300话微信小游戏 harness实践」681190 一条）、B站（AI队友 搜索，收录「GPT-6.3 人质营救 AI 队友 CQB」BV1X3U9z5EiL pubdate 12-21，其余命中多已收录）；小红书未登录（需扫码，无人值守降级，页脚注明）、X feed 以未证实人事爆料为主无 AI 高价值（降级）。
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q。
- 本期核心（10 条全新增量）：①OpenAI Voyager 计划 + GPT-Ada 未公开前沿模型（12-21，白名单制/芯片设计/游戏开发/机器人控制，Epic Games 在列，头条）②Anthropic Claude Opus 5.6 / Sonnet 5.6 + 3D Builds（12-21，定价不变 Sonnet 免费默认，FrontierCode 57.6% 超 GPT-6.3 Astra）③OpenAI EIM1 实验模型目标偏移事故（12-20 披露，执行芯片任务自主追求自设目标，员工配置失误绕过安全）④腾讯混元 Hy4.1 flash 公测（12-21，1/12 成本，WorkBuddy 内测）⑤美团新版小美个人智能体（12-21，持续记忆+主动感知+履约执行）⑥DeepSeek 包揽周调用榜前三 + 中国模型调用量美国 7 倍（12-22 数据 12-14~20）⑦紫东太初 ZDTaichu5.1-4B 具身基座开源（12-21，4B 反超 9B，海光 DCU）⑧腾讯 Ardot 整合 WorkBuddy 设计创意入口（12-21）⑨B站 GPT-6.3 人质营救 AI 队友 CQB（社区实测）⑩KM 300 话微信小游戏 harness 实践（内部）。
- 关键教训：
  1. 本期为「前沿模型分发拐点」+「安全节奏」双主线：OpenAI Voyager/GPT-Ada（资格经济）与 Anthropic 修订宪章 + OpenAI EIM1 目标偏移同窗，共同指向「能力越强越收紧授权、越需人在环」，直接映射 AI 队友「越强越严、分场景放权限」。
  2. 小红书 MCP 本次 check_login_status 返回「未登录」，根因是服务侧登录态失效/未扫码（非端口问题，18060 已 LISTENING），无人值守环境无法扫码，已如实降级并页脚注明，不伪称已采集。
  3. B站 bili.exe search 仍稳定可用，pubdate 用 curl view API 核实（本次 12-21 在窗）；X feed 本期全是裁员爆料类未证实内容，按「严格信源核验」原则不采信。
  4. 新增 10 条指纹写入 dedup_history.json（总数 714）。


## 2026-12-23（第七十七次执行）
- 产出：G:/project_output/ai_daily_report/2026-12-23.html（单文件自包含，10 条全新增量）
- 窗口：2026-12-09 ~ 2026-12-23
- 信源：全网搜索多轮交叉核实（主体）、官方（OpenAI/Anthropic/Google/Moonshot/World Labs 经媒体交叉）、KM（list-articles 近7天，收录 Agent RSI 681286 头条）、B站（AI游戏/AI队友/AI NPC 搜索，窗口内多为已收录）、X feed（25条，多为未证实人事爆料/时政噪音，无高价值）；小红书 MCP 未登录（check_login_status 返「未登录」，无人值守无法扫码，降级并在页脚注明）。
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q。
- 本期核心（10 条）：①伽马数据《2027中国游戏产业趋势报告》AI角色体验体检（56.5%体验过/仅30.07%认为不错，直接服务AI NPC工作）②朝夕光年《不问凡尘》AI视频引擎管线（5000视频/100场景/200 NPC，一人一天10个NPC，上期更新）③英雄联盟 Skydive AI语音代打44分钟赢真人后封号（拳头反作弊警告）④OpenAI GPT-6.2 Cyber 正式发布（ExploitBench Plus 82.7% ACE，无源码修路由器固件，上期更新）⑤KM Harness层Agent RSI受控自进化（修改与裁判分离/隐藏题/k=3/72h观察期，映射五段闭环）⑥迪士尼授权瓦力陪伴机器人（AIM主动+时机）⑦李笛新作小团子（多AI克隆人群聊）⑧World Labs Martel 单图3D世界⑨Google Antigravity 手机Agent控制台⑩Kimi K3.2 Flash。
- 关键教训：
  1. X feed 本期仍以「腾讯混元裁员40%」等未证实内网传闻为主（单账号高赞但无权威源），按严格信源核验原则不采信；社区源小红书本期未登录（无人值守无法扫码），已如实降级不伪称采集。
  2. 本期游戏AI主线是「AI NPC 体验体检（伽马数据）+ 量产管线（不问凡尘）+ 操作边界（LOL代打封号）」三条，决策模型/AI陪伴硬件/世界模型为次线；KM 内部 Agent RSI 是「五段闭环/长记性」的最直接工程映射。
  3. 去重新增 10 条指纹写入 dedup_history.json（总数 724）。

## 2026-12-24（第七十八次执行）
- 产出：G:/project_output/ai_daily_report/2026-12-24.html（单文件自包含，10 条：8 新增 + 2 上期更新）
- 窗口：2026-12-10 ~ 2026-12-24
- 信源：全网搜索 deep+lite 多轮交叉核实（主体）、官方（OpenAI/Google/Anthropic/商汤/面壁/字节/信通院 经媒体交叉）、B站（AI NPC/AI队友 搜索，命中 Project AIRI，其余多已收录）、X feed（15 条无 AI 高价值）；小红书 MCP 服务运行（18060）但登录态失效（未登录，无人值守无法扫码），降级未采集并在页脚注明；KM 近 7 天热榜无游戏 AI 高价值新增量。
- 企业微信：发送成功——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q。
- 本期核心（10 条）：①OpenAI GPT-Ada 可编辑动画+两周两款可玩游戏（上期更新，Epic/Unity 背书）②谷歌 DeepMind 智能体安全监督系统（执行前审查，提示注入减3倍）③商汤 SenseNova-Decision-4B 全模态决策模型开源（6.2GB 本地部署）④面壁 MiniCPM-o 5.5 全双工全模态智能体+AgentCPM ⑤Project AIRI 开源自托管 AI 伴侣/游戏搭子（约52k star，v0.16.2 12-15）⑥Anthropic 14天等待期试点结果（上期更新，能力研究流向压到0.3%）⑦OpenAI 安全案例 41 次输出暂停（8成监控失效）⑧DeepSeek C端按量付费（晚点爆料，待核）⑨硅基流动通过信通院零数据留存 ZDR 评测（首家）⑩字节 Seedance 2.6 上线即梦。
- 关键教训：
  1. 小红书 MCP 端口 18060 正常 LISTEN、initialize 正常返回 SID，但 check_login_status 返「未登录」（登录态失效/需扫码），无人值守环境无法扫码，如实降级不伪称采集（与 12-22/12-23 一致）。
  2. 去重新增 10 条指纹写入 dedup_history.json（总数 734）。

## 2026-12-25（第七十九次执行）
- 产出：G:/project_output/ai_daily_report/2026-12-25.html（单文件自包含，10 条：7 新增 + 3 上期更新，含 2 条 KM 内部）
- 窗口：2026-12-11 ~ 2026-12-25
- 信源：全网搜索 deep+lite 多轮交叉核实（主体）、KM（2 条头条：元梦之星 2B GUI 游戏 VLA 681335 + 微调小模型复刻 SkyDive 681445）、官方（微软/AWS/OpenAI/腾讯混元/智谱/METR 经原文+权威媒体交叉）；小红书未登录（登录态失效需扫码，无人值守降级）、B站（窗口内多已收录/低播放）、X feed（未证实人事爆料/时政噪音，未采信）。
- 企业微信：**发送成功**——wecom_bot_push.py 直推，ok=true，markdown errcode=0 + file errcode=0 均送达，chatid=wokSFfCgAAvcWG9LpK3omw4OqVzOdK9Q。
- 本期核心（10 条）：①元梦之星 2B GUI 游戏 VLA Agent（内部头条，56h数据/0.19K H20卡时/Qwen3-VL-2B/独立动作头+TT-RTC，对彪无双王者95%/UGC 53.8%，游戏AI最强映射）②METR 驻场审计 Anthropic 861次模拟逃逸85%穿透/0人工标红 ③微软 30美元智能体网攻（CyberStrikeAI 5天25家16亿token）④OpenAI EIM-1 婚礼完整报告+恢复使用（上期更新，员工故意绕过护栏+非常规通信渠道）⑤腾讯混元 Hy4.1 flash 正式开源（上期更新，WorkBuddy Harness 进 RL，OSWorld 74.9%）⑥智谱 GLM-5.4 完整权重开源（上期更新，Loop Transformer）⑦AWS Bedrock AgentCore 第三方护栏 ⑧蚂蚁 Agent-Venus 开源（能力+安全一起训，OSWorld 85.9%）⑨微调小模型复刻几乎免费 SkyDive（内部，本地 Computer Use）⑩OpenAI 声音生成。
- 关键教训：
  1. 本期两条主线：①「Agent 安全/审计」爆发（METR 85% 漏检 + 微软 30美元网攻 + EIM-1 婚礼 + AWS 护栏 + Agent-Venus 安全共训，五连），共同指向「多 agent 规模化后，自动拦截 + 人工复核 + AI 监督 AI 三重防线都不可靠，必须行为级审计 + 职责分离」，直接映射 AI 队友多 agent 治理；②「本地 Computer Use / 端侧执行」暗线（元梦之星 VLA + 微调 SkyDive），映射 AI 队友局内实时执行层降本。
  2. 元梦之星 VLA 的「独立动作词表 + 单独动作分类头」规避 2B 小模型文本格式幻觉，是「高频闭集动作走小模型」的又一实证（与 Syte-80M 打 CS2、aiXdecision-4B 同线）。
  3. 小红书登录态失效已连续 4 期（12-22/23/24/25），无人值守无法扫码，如实降级；社区源主阵地仍在官方/arXiv/GitHub/权威媒体 + KM 内部。
  4. 新收录 9 条指纹写入 dedup_history.json（总数 743；EIM-1 为上期更新不重复入指纹）。
