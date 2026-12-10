# 5-1 OpenClaw云端实战：从对话迈向执行-股票跟踪、竞品分析等

> 来源：前哨科技特训营（王煜全）· AI 小课要点 + 逐字稿提取。

## 本目录相邻

- 下一篇：[[5-10 如何用AI做游戏：ClaudeCode+ChatGPT从策划到开发]]

## 全文


> 系列：前哨AI小课 · 第五季（共 26 讲）
> 讲次：5-1 · 直播日期：2026-03-08
> 来源：前哨科技特训营 · AI小课（讲师 & 制作人 Tina，创新地图 VP）
> 索引：[[前哨AI小课第五季]]
> 整理：由《2026.8.30-【前哨AI小课】第五季要点总结.docx》转换，图文均来自原稿

---

## 【主要内容】

## 一、OpenClaw：云端部署 和 本地部署什么区别

## 二、实操案例：云端部署OpenClaw-设置股票追踪助手

1、kimi：OpenClaw一键部署、安装skills

- 设置飞书机器人：7×24 小时私人金融情报官

## 【补充】

```
3月12日【飞书】新推出了云部署openclaw，比kimi和minimax服务器更稳定，可以使用
一键部署地址：https://miaoda.feishu.cn/bot?open-from=claw_live
使用方法和第一节课讲的类似，所有云部署都差不多，都可以用课里的提示词去做具体定时任务应用。
```

## 【课前准备】

- 需购买kimi 199元/月的会员,小白一键部署
- https://www.kimi.com/
- 或 购买Minimax 39元/月会员，小白一键部署（限额大概45次专业任务）
- https://agent.minimaxi.com/
- 登陆飞书开放平台（需要用飞书随时控制Openclaw，做此项）
- https://open.feishu.cn/

## 【直播/回放地址】

https://apps2x1w9ld7667.h5.xet.citv.cn/v4/course/alive/l_69aa7bc4e4b0694c5b93925a?app_id=apps2X1w9ld7667&alive_mode=0&pro_id=p_69a525f9e4b0694c5b905323&type=2

### OpenClaw：云端部署 vs 本地部署什么区别？

### 1、OpenClaw

（原名 Clawdbot/Moltbot）是一个开源的 AI Agent智能体框架，允许用户构建具备长期记忆、技能调用和多平台接入能力的智能助手。其部署方式主要分为本地部署和云端部署。

![5-1 OpenClaw云端实战：从对话迈向执行-股票跟踪、竞品分析等 配图](/kb-media/qianshao5/5-1/01.png)

### Kimi Claw 和MaxClaw 是什么，有什么区别？

![5-1 OpenClaw云端实战：从对话迈向执行-股票跟踪、竞品分析等 配图](/kb-media/qianshao5/5-1/02.png)

随着 OpenClaw 的爆火，国内大模型厂Kimi和 MiniMax 分别推出了基于 OpenClaw 架构的云端托管服务，即 Kimi Claw 和 MaxClaw。

它们本质上是“OpenClaw+自家大模型+SaaS化服务”的结合体，旨在降低用户使用门槛。

### 体验区别

- Kimi Claw：更偏向“个人超级助理”上手体验：极度简化，用户在 Kimi 对话框或特定页面点击“创建 Claw”即可，系统自动配置好技能库。
- 强项：利用 Kimi 强大的长上下文窗口，非常适合让 AI 阅读几百页的 PDF 后自动总结并执行后续任务（如写研报、整理会议纪要）。其技能库在社区活跃度上目前略占优势。
- 局限：封闭在 Kimi 生态内，虽然支持推送，但在自定义工作流的灵活性上不如本地部署的 OpenClaw。
- MaxClaw：更偏向“企业/团队效能工具”上手体验：提供更丰富的“专家角色”预设。用户可以像组建团队一样，调用不同的 Agent 完成特定任务（如一个负责搜图，一个负责写代码）。
- 强项：M2.5 模型在代码生成和工具调用的稳定性上表现优异。
- 局限：在超长文档的深度理解能力上，可能略逊于 Kimi K2.5 的专精表现。

### 关于 OpenClaw 部署选择：

云端部署则适合普通用户：无需配置环境，一键即可体验核心功能。

- 本地部署适合技术爱好者：您可借助 Claude Code、Codex 等工具深度参与 OpenClaw 的‘养虾’过程，持续定制与改进。

## 二、实操案例：云端部署OpenClaw-设置股票追踪助手

### kimi：OpenClaw一键部署、安装skills

### 小白无痛入门，立刻用上！

### Kimi： 199会员，云服务一键部署

- 地址：https://www.kimi.com/
- 或
- Minimax ：39元/月会员，云服务一键部署（限额大概45次专业任务）
- 地址：https://agent.minimaxi.com/

（就买一个月，然后在支付宝/微信里把连续包月取消）

![5-1 OpenClaw云端实战：从对话迈向执行-股票跟踪、竞品分析等 配图](/kb-media/qianshao5/5-1/03.png)

![5-1 OpenClaw云端实战：从对话迈向执行-股票跟踪、竞品分析等 配图](/kb-media/qianshao5/5-1/04.png)

- （1）安装skills

### 提示词：

- 看看最近股票有什么机会，你先去搜索获取的A股行情数据和分析思路的 Skill，然后安装Skill分析。

### 提示词：

- 做一份竞品分析，先找一个适合的竞品分析 Skill，再按步骤询问我必要信息。
- （2）定时任务模板：
- 提示词：
- 在【时间】执行【任务】，输出【格式】，并遵守【约束】

### 2、设置飞书机器人：7×24 小时私人金融情报官

- 提示词：帮我配置飞书机器人

### 飞书开放平台

- https://open.feishu.cn/
- （1）点击「创建企业自建应用」
- （2）添加应用能力-机器人
- （3）权限管理

### 批量导入导出权限-》粘贴代码-》申请开通、确认

{  "scopes": {    "tenant": [      "base:app:copy",      "base:app:create",      "base:app:read",      "base:app:update",      "base:collaborator:create",      "base:collaborator:delete",      "base:collaborator:read",      "base:dashboard:copy",      "base:dashboard:read",      "base:field:create",      "base:field:delete",      "base:field:read",      "base:field:update",      "base:form:read",      "base:form:update",      "base:record:create",      "base:record:delete",      "base:record:read",      "base:record:retrieve",      "base:record:update",      "base:role:create",      "base:role:delete",      "base:role:read",      "base:role:update",      "base:table:create",      "base:table:delete",      "base:table:read",      "base:table:update",      "base:view:read",      "base:view:write_only",      "bitable:app",      "bitable:app:readonly",      "board:whiteboard:node:create",      "board:whiteboard:node:delete",      "board:whiteboard:node:read",      "board:whiteboard:node:update",      "contact:contact.base:readonly",      "contact:user.base:readonly",      "contact:user.employee_id:readonly",      "contact:user.employee_number:read",      "contact:user.id:readonly",      "docs:doc",      "docs:doc:readonly",      "docs:document.comment:create",      "docs:document.comment:read",      "docs:document.comment:update",      "docs:document.comment:write_only",      "docs:document.content:read",      "docs:document.media:download",      "docs:document.media:upload",      "docs:document.subscription",      "docs:document.subscription:read",      "docs:document:copy",      "docs:document:export",      "docs:document:import",      "docs:event.document_deleted:read",      "docs:event.document_edited:read",      "docs:event.document_opened:read",      "docs:event:subscribe",      "docs:permission.member",      "docs:permission.member:auth",      "docs:permission.member:create",      "docs:permission.member:delete",      "docs:permission.member:readonly",      "docs:permission.member:retrieve",      "docs:permission.member:transfer",      "docs:permission.member:update",      "docs:permission.setting",      "docs:permission.setting:read",      "docs:permission.setting:readonly",      "docs:permission.setting:write_only",      "docx:document",      "docx:document.block:convert",      "docx:document:create",      "docx:document:readonly",      "drive:drive",      "drive:drive.metadata:readonly",      "drive:drive.search:readonly",      "drive:drive:readonly",      "drive:drive:version",      "drive:drive:version:readonly",      "drive:export:readonly",      "drive:file",      "drive:file.like:readonly",      "drive:file.meta.sec_label.read_only",      "drive:file:download",      "drive:file:readonly",      "drive:file:upload",      "drive:file:view_record:readonly",      "event:ip_list",      "im:app_feed_card:write",      "im:biz_entity_tag_relation:read",      "im:biz_entity_tag_relation:write",      "im:chat",      "im:chat.access_event.bot_p2p_chat:read",      "im:chat.announcement:read",      "im:chat.announcement:write_only",      "im:chat.chat_pins:read",      "im:chat.chat_pins:write_only",      "im:chat.collab_plugins:read",      "im:chat.collab_plugins:write_only",      "im:chat.managers:write_only",      "im:chat.members:bot_access",      "im:chat.members:read",      "im:chat.members:write_only",      "im:chat.menu_tree:read",      "im:chat.menu_tree:write_only",      "im:chat.moderation:read",      "im:chat.tabs:read",      "im:chat.tabs:write_only",      "im:chat.top_notice:write_only",      "im:chat.widgets:read",      "im:chat.widgets:write_only",      "im:chat:create",      "im:chat:delete",      "im:chat:moderation:write_only",      "im:chat:operate_as_owner",      "im:chat:read",      "im:chat:readonly",      "im:chat:update",      "im:datasync.feed_card.time_sensitive:write",      "im:message",      "im:message.group_at_msg:readonly",      "im:message.group_msg",      "im:message.p2p_msg:readonly",      "im:message.pins:read",      "im:message.pins:write_only",      "im:message.reactions:read",      "im:message.reactions:write_only",      "im:message.urgent",      "im:message.urgent.status:write",      "im:message.urgent:phone",      "im:message.urgent:sms",      "im:message:readonly",      "im:message:recall",      "im:message:send_as_bot",      "im:message:send_multi_depts",      "im:message:send_multi_users",      "im:message:send_sys_msg",      "im:message:update",      "im:resource",      "im:tag:read",      "im:tag:write",      "im:url_preview.update",      "im:user_agent:read",      "sheets:spreadsheet",      "sheets:spreadsheet.meta:read",      "sheets:spreadsheet.meta:write_only",      "sheets:spreadsheet:create",      "sheets:spreadsheet:read",      "sheets:spreadsheet:readonly",      "sheets:spreadsheet:write_only",      "space:document.event:read",      "space:document:delete",      "space:document:move",      "space:document:retrieve",      "space:document:shortcut",      "space:folder:create",      "wiki:member:create",      "wiki:member:retrieve",      "wiki:member:update",      "wiki:node:copy",      "wiki:node:create",      "wiki:node:move",      "wiki:node:read",      "wiki:node:retrieve",      "wiki:node:update",      "wiki:setting:read",      "wiki:setting:write_only",      "wiki:space:read",      "wiki:space:retrieve",      "wiki:space:write_only",      "wiki:wiki",      "wiki:wiki:readonly"    ]  }}

```
{
"scopes": {
"tenant": [
"base:app:copy",
"base:app:create",
"base:app:read",
"base:app:update",
"base:collaborator:create",
"base:collaborator:delete",
"base:collaborator:read",
"base:dashboard:copy",
"base:dashboard:read",
"base:field:create",
"base:field:delete",
"base:field:read",
"base:field:update",
"base:form:read",
"base:form:update",
"base:record:create",
"base:record:delete",
"base:record:read",
"base:record:retrieve",
"base:record:update",
"base:role:create",
"base:role:delete",
"base:role:read",
"base:role:update",
"base:table:create",
"base:table:delete",
"base:table:read",
"base:table:update",
"base:view:read",
"base:view:write_only",
"bitable:app",
"bitable:app:readonly",
"board:whiteboard:node:create",
"board:whiteboard:node:delete",
"board:whiteboard:node:read",
"board:whiteboard:node:update",
"contact:contact.base:readonly",
"contact:user.base:readonly",
"contact:user.employee_id:readonly",
"contact:user.employee_number:read",
"contact:user.id:readonly",
"docs:doc",
"docs:doc:readonly",
"docs:document.comment:create",
"docs:document.comment:read",
"docs:document.comment:update",
"docs:document.comment:write_only",
"docs:document.content:read",
"docs:document.media:download",
"docs:document.media:upload",
"docs:document.subscription",
"docs:document.subscription:read",
"docs:document:copy",
"docs:document:export",
"docs:document:import",
"docs:event.document_deleted:read",
"docs:event.document_edited:read",
"docs:event.document_opened:read",
"docs:event:subscribe",
"docs:permission.member",
"docs:permission.member:auth",
"docs:permission.member:create",
"docs:permission.member:delete",
"docs:permission.member:readonly",
"docs:permission.member:retrieve",
"docs:permission.member:transfer",
"docs:permission.member:update",
"docs:permission.setting",
"docs:permission.setting:read",
"docs:permission.setting:readonly",
"docs:permission.setting:write_only",
"docx:document",
"docx:document.block:convert",
"docx:document:create",
"docx:document:readonly",
"drive:drive",
"drive:drive.metadata:readonly",
"drive:drive.search:readonly",
"drive:drive:readonly",
"drive:drive:version",
"drive:drive:version:readonly",
"drive:export:readonly",
"drive:file",
"drive:file.like:readonly",
"drive:file.meta.sec_label.read_only",
"drive:file:download",
"drive:file:readonly",
"drive:file:upload",
"drive:file:view_record:readonly",
"event:ip_list",
"im:app_feed_card:write",
"im:biz_entity_tag_relation:read",
"im:biz_entity_tag_relation:write",
"im:chat",
"im:chat.access_event.bot_p2p_chat:read",
"im:chat.announcement:read",
"im:chat.announcement:write_only",
"im:chat.chat_pins:read",
"im:chat.chat_pins:write_only",
"im:chat.collab_plugins:read",
"im:chat.collab_plugins:write_only",
"im:chat.managers:write_only",
"im:chat.members:bot_access",
"im:chat.members:read",
"im:chat.members:write_only",
"im:chat.menu_tree:read",
"im:chat.menu_tree:write_only",
"im:chat.moderation:read",
"im:chat.tabs:read",
"im:chat.tabs:write_only",
"im:chat.top_notice:write_only",
"im:chat.widgets:read",
"im:chat.widgets:write_only",
"im:chat:create",
"im:chat:delete",
"im:chat:moderation:write_only",
"im:chat:operate_as_owner",
"im:chat:read",
"im:chat:readonly",
"im:chat:update",
"im:datasync.feed_card.time_sensitive:write",
"im:message",
"im:message.group_at_msg:readonly",
"im:message.group_msg",
"im:message.p2p_msg:readonly",
"im:message.pins:read",
"im:message.pins:write_only",
"im:message.reactions:read",
"im:message.reactions:write_only",
"im:message.urgent",
"im:message.urgent.status:write",
"im:message.urgent:phone",
"im:message.urgent:sms",
"im:message:readonly",
"im:message:recall",
"im:message:send_as_bot",
"im:message:send_multi_depts",
"im:message:send_multi_users",
"im:message:send_sys_msg",
"im:message:update",
"im:resource",
"im:tag:read",
"im:tag:write",
"im:url_preview.update",
"im:user_agent:read",
"sheets:spreadsheet",
"sheets:spreadsheet.meta:read",
"sheets:spreadsheet.meta:write_only",
"sheets:spreadsheet:create",
"sheets:spreadsheet:read",
"sheets:spreadsheet:readonly",
"sheets:spreadsheet:write_only",
"space:document.event:read",
"space:document:delete",
"space:document:move",
"space:document:retrieve",
"space:document:shortcut",
"space:folder:create",
"wiki:member:create",
"wiki:member:retrieve",
"wiki:member:update",
"wiki:node:copy",
"wiki:node:create",
"wiki:node:move",
"wiki:node:read",
"wiki:node:retrieve",
"wiki:node:update",
"wiki:setting:read",
"wiki:setting:write_only",
"wiki:space:read",
"wiki:space:retrieve",
"wiki:space:write_only",
"wiki:wiki",
"wiki:wiki:readonly"
]
}
}
```

（4）获得APPID

- 应用凭证与基础信息-》APP ID、App Secret

### 提示词：

- 请你配置飞书机器人，我的APP ID：      ，APP Secret：
- 发给Claw对话框。

![5-1 OpenClaw云端实战：从对话迈向执行-股票跟踪、竞品分析等 配图](/kb-media/qianshao5/5-1/05.png)

（5）事件与回调：

### 1-订阅方式-》长连接接收事件

### 2-添加事件

### 搜索：接收消息 -确认添加

![5-1 OpenClaw云端实战：从对话迈向执行-股票跟踪、竞品分析等 配图](/kb-media/qianshao5/5-1/06.png)

![5-1 OpenClaw云端实战：从对话迈向执行-股票跟踪、竞品分析等 配图](/kb-media/qianshao5/5-1/07.png)

（6）发布

### 创建版本

![5-1 OpenClaw云端实战：从对话迈向执行-股票跟踪、竞品分析等 配图](/kb-media/qianshao5/5-1/08.png)

- 部分成员-编辑 ，可以设定除了你之外，公司内哪些成员可以用这个机器人。

![5-1 OpenClaw云端实战：从对话迈向执行-股票跟踪、竞品分析等 配图](/kb-media/qianshao5/5-1/09.png)

### 打开手机飞书-开发者小助手-》打开应用

![5-1 OpenClaw云端实战：从对话迈向执行-股票跟踪、竞品分析等 配图](/kb-media/qianshao5/5-1/10.jpg)

### 实操案例：股票跟踪-提示词：

- 启动股票监控任务。
- 监控标的：地平线、黑芝麻智能、中芯国际、MiniMax、特斯拉 (TSLA)、 英伟达 (NVDA.US)、Roblox、Coinbase、Robinhood
- 预警规则：
- 任意股票跌幅超过 3% 时，立即报警。
- 任意股票涨幅超过 5% 时，立即报警。
- 检查频率：每 60秒一次。
- 请在飞书中以美观的卡片形式推送报警信息，并附带该股票最近一条相关新闻标题。
- 如要获取美股股价，需要用美股API：Finnhub，我的API key是：

### 去申请美股数据API 免费的：

- https://finnhub.io/

![5-1 OpenClaw云端实战：从对话迈向执行-股票跟踪、竞品分析等 配图](/kb-media/qianshao5/5-1/11.jpg)

![5-1 OpenClaw云端实战：从对话迈向执行-股票跟踪、竞品分析等 配图](/kb-media/qianshao5/5-1/12.jpg)

### 实操案例：科技企业发展趋势跟踪

### 提示词：

- 定时任务：科技企业跟踪
- 每天14：00发布企业跟踪报告，分5个行业·主题搜索下面企业24小时内新闻，按照5个主题发送5个消息，列出改主题企业、有哪些重要新闻影响公司股价或者未来发展的，没有新闻就写无重要新闻。要给出新闻原文链接，务必是真实信息。

### 电池行业：宁德时代，[[比亚迪]]、LG

### 行业2：xxx 企业，xxxx企业

### 实操案例：情绪面监控与新闻舆情分析

### 提示词：

- 启动舆情监控任务。
- 监控关键词：[宁德时代, "电动车电池行业政策"]。
- 监控频率：每 1小时扫描一次。
- 触发条件：
- 当检测到情感评分低于 40 分（负面）的新闻时，立即推送。
- 重点识别：业绩下滑、监管处罚、高管变动。
- 请以“【舆情警报】+ 标题”的格式推送，并在正文中用一句话总结该新闻对股价的潜在影响（利空/中性/利好）。

### 提示词：

- 启动黄金投资舆情监控任务。
- 监控关键词：["国际金价", "现货黄金", "XAUUSD", "美联储利率", "非农数据", "CPI通胀", "地缘政治", "央行购金", "美元指数"]。
- 监控频率：每 10 分钟扫描一次全球财经新闻及社交媒体热点。
- 触发条件：
- 当检测到情感评分低于 40 分（对金价构成负面冲击）的新闻时，立即推送。
- 重点识别以下利空因素：
- 1. 美联储鹰派发言或加息预期升温。
- 2. 美国宏观经济数据超预期强劲（如非农就业、CPI高企）。
- 3. 美元指数大幅走强。
- 4. 地缘政治局势突然缓和（避险情绪消退）。
- 5. 主要央行暂停购金或抛售黄金储备。
- 6. 技术性破位（如跌破关键支撑位）的市场评论。
- 输出格式要求：
- 标题格式：【📉黄金利空警报】+ 新闻标题
- 正文内容：用一句话总结该新闻对金价的潜在影响逻辑（例如：“美联储官员暗示推迟降息，导致美元走强，预计短期压制金价上行空间”）。
- 附加信息：若新闻中包含具体数据（如利率决议数值、非农人数），请在文末标注。

### 注：

- 如果Kimi Claw对话框一直显示加载状态，可以尝试再发一条消息，或者重新刷新页面。
- 如果依然没有反馈，可以尝试在设置内重启服务，服务重启完成后和 Kimi Claw 对话看是否可以得到反馈。
- 以上方式均不可行，可以尝试在设置内点击【自动修复 Kimi Claw】。

### 提示词：

- 竞品分析，跟踪24小时内宁德时代和比亚迪 电动车电池的新闻、市场情况、产品技术、海外销售，每天13：00发给我报告。

---

## 反向链接

> 以下页面正向链接到本页（双向链接的另一半）。

- **AI小课**：[[5-10 如何用AI做游戏：ClaudeCode+ChatGPT从策划到开发]], [[5-10 如何用AI做游戏：ClaudeCode+ChatGPT从策划到开发]]