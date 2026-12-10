# 5-18 如何从零搭建AI Agent智能体

> 来源：前哨科技特训营（王煜全）· AI 小课要点 + 逐字稿提取。

## 本目录相邻

- 上一篇：[[5-17 如何用ClaudeCode+Godot开发游戏]]
- 下一篇：[[5-19 如何用Codex开发AI拍照姿势助手]]

## 全文


> 系列：前哨AI小课 · 第五季（共 26 讲）
> 讲次：5-18 · 直播日期：2026-07-05
> 来源：前哨科技特训营 · AI小课（讲师 & 制作人 Tina，创新地图 VP）
> 索引：[[前哨AI小课第五季]]
> 整理：由《2026.8.30-【前哨AI小课】第五季要点总结.docx》转换，图文均来自原稿

---

## 【主要内容】

### AI智能体的核心架构

### 案例：ClaudeCode架构和核心思想

### 从零搭建一个编程Agent智能体

Agent Loop、工具系统、Prompt与上下文管理、CLI 与 Session 、Streaming 与并行执行、权限系统、上下文压缩、记忆与技能、MCP集成与多智能体扩展

## 三、实操案例：开发AI服药提醒应用

## 【直播/回放地址】

https://apps2x1w9ld7667.h5.xet.pomoho.com/v4/course/alive/l_6a44e31ce4b0694c3522f707?app_id=apps2X1w9ld7667&alive_mode=0&pro_id=p_69a525f9e4b0694c5b905323&type=2

## 【课前准备】

- 科学上网
- ClaudeCode(学完第三节课)

## 一、AI智能体的核心架构

### 案例：ClaudeCode架构和核心思想

![5-18 如何从零搭建AI Agent智能体 配图](/kb-media/qianshao5/5-18/01.png)

Claude Code 的本质是一个生存在终端（Terminal）里的高阶自主智能体（Agent）。它之所以能像真正的程序员一样阅读代码、定位 Bug 并执行任务，主要依赖以下四大核心模块。

- Agent Loop (核心控制循环): 这是整个系统的“大脑”。它采用了典型的 ReAct (Reason + Act) 模式。Agent 会在一个无限循环中持续进行：“观察当前状态 -> 思考下一步策略 -> 调用工具执行 -> 收集执行结果”，直到判定用户下发的任务已经彻底完成。
- Tool System & MCP (工具生态): 大语言模型本身没有行动能力，需要通过工具系统来操作宿主环境。该架构大量借鉴了 MCP (Model Context Protocol) 的思想，赋予了 Agent 读写本地文件、执行 Bash 命令（如 npm run build 或 git commit）、解析 AST（抽象语法树）以及进行全局搜索的能力。
- Context Engineering (上下文工程): 面对庞大的代码库，系统不能将所有文件都塞进模型的 Context Window。架构中包含了精准的上下文管理机制：例如自动生成 Repo Map（代码库结构图），以及在多轮对话中进行 Token 裁剪（Token Pruning）和历史记忆压缩，确保模型始终抓住重点而不丢失关键逻辑。
- Human-in-the-loop (安全防线): 终端交互层（REPL）不仅负责接收指令，还充当着安全闸门。对于删除文件、大面积覆写代码或提交远端库等高危操作，Agent 会强制挂起并请求人类用户的 [Y/n] 授权，保证系统行为完全可控。

![5-18 如何从零搭建AI Agent智能体 配图](/kb-media/qianshao5/5-18/02.png)

![5-18 如何从零搭建AI Agent智能体 配图](/kb-media/qianshao5/5-18/03.png)

## 二、从零构建一个编程Agent智能体

### 项目地址：

https://github.com/Windy3f3f3f3f/claude-code-from-scratch

本项目用 ~4300 行代码（TypeScript 和 Python 两个版本分别实现）复现了 Claude Code 的核心架构——Agent Loop、13 个工具（含并行执行 + 流式早期启动）、4 层上下文压缩、语义记忆召回、技能系统、多 Agent、MCP 集成……每一步都对照真实源码讲解"它怎么做的以及是怎么简化的"。

### 这个项目有什么用？

### 学习 Claude Code 原理：

看懂 LLM 如何循环调用工具、读写代码、跑命令、修复问题。

### 搭一个简化版 AI 编程智能体：

可在本地项目里读文件、改文件、搜索、执行 Bash、调用 MCP。

### 学习开发 Agent 框架：

改工具系统、权限策略、记忆系统、SubAgent、Skills。

### Claude和Claude Code区别

Claude 只是"大脑"。

### Claude Code 是： 大脑 + 工具 + 执行能力

### 2、Agent 是什么？

Agent 可以理解成：一个 AI 项目经理。

例如：

修复登录 Bug

```
修复登录 Bug
```

Agent 不会马上写代码。

它会：

第一步↓看看项目结构↓第二步 找到 login.ts↓第三步 阅读代码↓第四步 发现 Bug↓第五步 修改代码↓第六步 运行测试↓第七步 如果失败 继续修改

```
第一步
↓
看看项目结构
↓
第二步 找到 login.ts
↓
第三步 阅读代码
↓
第四步 发现 Bug
↓
第五步 修改代码
↓
第六步 运行测试
↓
第七步 如果失败 继续修改
```

是不是很像一个人在干活？

Agent 核心是：负责安排工作流程。

### 3、什么是 Agent Loop？

整个 Claude Code 最重要的就是：Agent Loop。

一句话：

用户提出需求        │        ▼整理上下文（代码、Git、历史、记忆）        │        ▼Claude 思考下一步        │        ▼如果需要，就调用工具        │        ▼程序执行工具（读文件、改代码、跑测试……）        │        ▼把执行结果返回 Claude        │        ▼Claude 根据新信息继续思考        │        ▼不断循环，直到任务完成

```
用户提出需求
│
▼
整理上下文（代码、Git、历史、记忆）
│
▼
Claude 思考下一步
│
▼
如果需要，就调用工具
│
▼
程序执行工具（读文件、改代码、跑测试……）
│
▼
把执行结果返回 Claude
│
▼
Claude 根据新信息继续思考
│
▼
不断循环，直到任务完成
```

这就是 Agent Loop。

这就是整个项目最核心的东西。

```
项目里面：agent.ts 几乎就是在干这件事。
```

### 4、Tool 工具为什么这么重要？

Claude 自己不能：

❌ 打开 VSCode

❌ 修改文件

❌ Git Commit

❌ 运行 npm test

Claude Code 给它准备了一整个工具箱：

ReadWriteEditGlobGrepBashGitTodoWebFetchMCPSubAgent

```
Read
Write
Edit
Glob
Grep
Bash
Git
Todo
WebFetch
MCP
SubAgent
```

例如用户：

帮我修 Bug

```
帮我修 Bug
```

Claude：

先 Grep 搜一下↓Read 文件↓Edit 修改↓Bash 跑测试↓Git Diff 看修改↓完成

```
先 Grep 搜一下
↓
Read 文件
↓
Edit 修改
↓
Bash 跑测试
↓
Git Diff 看修改
↓
完成
```

所以：

Claude 负责思考。Tool 负责干活。

### 5、Context（上下文）是什么？

假设你说：

修一下登录 Bug

```
修一下登录 Bug
```

Claude 根本不知道：

login.ts在哪？项目结构？数据库？Git？README？CLAUDE.md？

```
login.ts
在哪？
项目结构？
数据库？
Git？
README？
CLAUDE.md？
```

所以 Claude Code 会先准备：

System Prompt+聊天记录+项目目录+Git 状态+打开的文件+CLAUDE.md+Memory+Tool Schema

```
System Prompt
+
聊天记录
+
项目目录
+
Git 状态
+
打开的文件
+
CLAUDE.md
+
Memory
+
Tool Schema
```

全部打包。这一步叫：

Context Assemble

```
Context Assemble
```

就是：把所有资料整理好，再交给 Claude。

### 6、Memory 是什么？

Claude 本身没有长期记忆。

今天聊天：

我喜欢 TypeScript

```
我喜欢 TypeScript
```

明天：Claude 就忘了。

所以 Claude Code 会：

记住：用户喜欢 TypeScript↓保存 Memory↓以后自动读取

```
记住：
用户喜欢 TypeScript
↓
保存 Memory
↓
以后自动读取
```

所以Memory 就像AI 的笔记本。

### 7、MCP 是什么？

MCP 其实就是插件。

Claude 自己不会：

GitHubNotionFigma数据库浏览器

```
GitHub
Notion
Figma
数据库
浏览器
```

MCP就是告诉 Claude：

这里有一个工具：GitHub Tool你可以调用。

```
这里有一个工具：
GitHub Tool
你可以调用。
```

所以：

Claude↓MCP↓GitHub API

```
Claude
↓
MCP
↓
GitHub API
```

### 8、子智能体 SubAgent有什么用？

假设：

整个项目：5000 个文件

```
整个项目：
5000 个文件
```

Claude 一个人看不过来，于是：

主 Agent↓派出去↓Agent A检查前端Agent B检查后端Agent C检查数据库↓全部汇报↓主 Agent总结

```
主 Agent
↓
派出去
↓
Agent A
检查前端
Agent B
检查后端
Agent C
检查数据库
↓
全部汇报
↓
主 Agent
总结
```

主Agent像项目经理，把活派出去。

把 Claude Code 想成一家软件公司的团队：

- Claude模型：资深程序员，负责思考和决策。
- Agent（总指挥）：项目经理，决定下一步该做什么。
- Tools（工具）：员工和设备，负责读文件、改代码、运行测试、操作 Git。
- Context（上下文）：项目资料柜，里面放着代码、文档、聊天记录、Git 状态等。
- Memory（记忆）：团队知识库，记录长期偏好和经验。
- Skills（技能）：标准操作流程（SOP），例如“如何发布版本”“如何写 Commit”。
- MCP：外部合作伙伴，帮团队连接 GitHub、数据库、浏览器等系统。
- SubAgent（子代理）：外包小组或专项小队，同时处理不同子任务。

## 三、实操案例：用ClaudeCode开发服药提醒智能体

### 提示词：

任务：在【MediReminder2】文件夹中开发一个新项目，名字叫：Tina服药提醒智能体需求：开发一个AI服药提醒智能体应用，手机和电脑都可以访问的网站，响应式布局。项目目标：  用户可以拍摄药盒/药瓶照片，AI自动识别药品名称、规格、有效期、说明文字。用户确认后，系统生成服药提醒和药品过期提醒。用户可以记录“已服用 / 延后 /跳过”。MVP 功能：  用户注册登录（用邮箱注册和登陆）  拍照上传药品图片  AI 识别药品信息  用户确认识别结果  新增药品  设置服药提醒时间  本地推送通知  药品过期提醒  服药记录  今日待服药列表

```
任务：在【MediReminder2】文件夹中开发一个新项目，名字叫：Tina服药提醒智能体
需求：开发一个AI服药提醒智能体应用，手机和电脑都可以访问的网站，响应式布局。
项目目标：
用户可以拍摄药盒/药瓶照片，AI自动识别药品名称、规格、有效期、说明文字。用户确认后，系统生成服药提醒和药品过期提醒。用户可以记录“已服用 / 延后 /跳过”。
MVP 功能：
用户注册登录（用邮箱注册和登陆）
拍照上传药品图片
AI 识别药品信息
用户确认识别结果
新增药品
设置服药提醒时间
本地推送通知
药品过期提醒
服药记录
今日待服药列表
```

![5-18 如何从零搭建AI Agent智能体 配图](/kb-media/qianshao5/5-18/04.png)

### 提醒AI技术栈加上Supabase数据库

![5-18 如何从零搭建AI Agent智能体 配图](/kb-media/qianshao5/5-18/05.png)

![5-18 如何从零搭建AI Agent智能体 配图](/kb-media/qianshao5/5-18/06.png)

![5-18 如何从零搭建AI Agent智能体 配图](/kb-media/qianshao5/5-18/07.png)

### 提示词：

开启auto mode on

![5-18 如何从零搭建AI Agent智能体 配图](/kb-media/qianshao5/5-18/08.png)

![5-18 如何从零搭建AI Agent智能体 配图](/kb-media/qianshao5/5-18/09.png)

去supabase创建数据库：（邮箱即可注册 ，可免费创建2个项目数据库）

https://supabase.com/

![5-18 如何从零搭建AI Agent智能体 配图](/kb-media/qianshao5/5-18/10.png)

### API URL地址：

![5-18 如何从零搭建AI Agent智能体 配图](/kb-media/qianshao5/5-18/11.png)

### key的查看地址：

![5-18 如何从零搭建AI Agent智能体 配图](/kb-media/qianshao5/5-18/12.png)

把supabase的URL和两个key 发给claudecode，他就会帮你设置好。

然后cc就会启动项目，

在浏览器打开，邮箱登录后，拍图上传自动识别。

AI大模型 ，需要选一个有多模态能力的，比如GPT4o、千问系列都可以。

![5-18 如何从零搭建AI Agent智能体 配图](/kb-media/qianshao5/5-18/13.png)

![5-18 如何从零搭建AI Agent智能体 配图](/kb-media/qianshao5/5-18/14.png)

![5-18 如何从零搭建AI Agent智能体 配图](/kb-media/qianshao5/5-18/15.png)

---

## 反向链接

> 以下页面正向链接到本页（双向链接的另一半）。

- **AI小课**：[[5-17 如何用ClaudeCode+Godot开发游戏]], [[5-19 如何用Codex开发AI拍照姿势助手]], [[5-17 如何用ClaudeCode+Godot开发游戏]], [[5-19 如何用Codex开发AI拍照姿势应用]]