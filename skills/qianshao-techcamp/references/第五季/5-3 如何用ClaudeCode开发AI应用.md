# 5-3 如何用ClaudeCode开发AI应用

> 来源：前哨科技特训营（王煜全）· AI 小课要点 + 逐字稿提取。

## 本目录相邻

- 上一篇：[[5-26 如何用Codex开发3D星系／3D机器人等教学应用]]
- 下一篇：[[5-4 如何用AI制作漫剧和短剧：英语视频、邵氏短片、小说漫剧]]

## 全文


> 系列：前哨AI小课 · 第五季（共 26 讲）
> 讲次：5-3 · 直播日期：2026-03-22
> 来源：前哨科技特训营 · AI小课（讲师 & 制作人 Tina，创新地图 VP）
> 索引：[[前哨AI小课第五季]]
> 整理：由《2026.8.30-【前哨AI小课】第五季要点总结.docx》转换，图文均来自原稿

---

## 【主要内容】

- ClaudeCode安装和配置

### 实操案例1: 如何用ClaudeCode开发网站

OpenClaw龙虾应用案例聚合站

### 实操案例2: 如何用ClaudeCode开发应用

### 一键抠图、变高清、缩图等

## 【直播/回放地址】

https://apps2x1w9ld7667.h5.xet.citv.cn/v4/course/alive/l_69ba5ca0e4b0694c5b9c512c?app_id=apps2X1w9ld7667&alive_mode=0&pro_id=p_69a525f9e4b0694c5b905323&type=2

## 【课前准备】

（1）玩AI开发，第一步科学上网-解决自己的基础设施

（2）Claude模型API key

- 【中国用户包括香港等】即使用科学上网，也会经常被Claude封号，

### 建议用Claude Code镜像中转站API：

- https://aicodewith.com/zh/login?tab=register&invitation=CW4TQCIN

（3）提前安装好nodejs

### Node.js安装地址：

- https://nodejs.org/en/download

### ClaudeCode安装和配置

### 1、Claude Code介绍：

- 是一个基于终端（CLI）的 AI 编程助手/智能体。
- 硅谷科技公司开发主要用这个，代码质量更高，bug更少，在处理复杂任务、多文件操作、代码重构和架构设计方面表现更优，适合大型项目和复杂系统开发。
- • Claude 官网API
- 采用 按量计费 或 订阅制 结合 按需付费 的模式：（具体多少量官网实时更新）
- ◦ Pro 会员：每月 $20 美元，提供基本使用量（看官网 经常变）。
- ◦ Max 会员：每月$200美元，提供更高使用量和优先访问权限。
- ◦ 按需付费：根据实际使用量（如 token 消耗）计费。

### 2、Claude Code安装

![5-3 如何用ClaudeCode开发AI应用 配图](/kb-media/qianshao5/5-3/01.png)

- 缺什么环境，就问豆包、千问指导自己去安装即可。
- Claude Code 是目前最先进的AI Agent智能体，不仅能AI编程还能做AI助手。
- 安装 Claude Code 之前，必须确保已安装 Node.js 18.0 或更高版本。

### Node.js安装地址：

- https://nodejs.org/en/download

### Node.js安装教程：

- https://blog.csdn.net/Natsuago/article/details/145567734

### 安装步骤：

- （1）确认自己电脑已经安装了 node.js
- cmd窗口

node --version

```
node --version
```

- （2）安装claude code
- 使用 Node.js 的包管理工具 npm 将 @anthropic-ai/claude-code 这个包全局安装到你的系统中。

npm install -g @anthropic-ai/claude-code

```
npm install -g @anthropic-ai/claude-code
```

- （3）验证安装是否成功

### 查看版本号

claude --version

```
claude --version
```

![5-3 如何用ClaudeCode开发AI应用 配图](/kb-media/qianshao5/5-3/02.png)

- （4）设置claude API key

| 【海外用户】美国用户直接官网买会员，创建api key：<br>https://www.anthropic.com/<br>配置系统环境变量：<br>变量名：ANTHROPIC_AUTH_TOKEN<br>变量值：sk-开头的你的API密钥<br>变量名：ANTHROPIC_BASE_URL<br>变量值：https://api.anthropic.com |
| --- |

- 【中国用户包括香港等】即使用科学上网，也会经常被Claude封号，

### 建议用Claude Code镜像中转站API：

- https://aicodewith.com/zh/login?tab=register&invitation=CW4TQCIN

### 注册登录后，创建新密钥

![5-3 如何用ClaudeCode开发AI应用 配图](/kb-media/qianshao5/5-3/03.png)

### 配置模型API ：设置环境变量

- 点击环境变量

![5-3 如何用ClaudeCode开发AI应用 配图](/kb-media/qianshao5/5-3/04.png)

- 点击新建，然后创建两个系统变量：
- ANTHROPIC_AUTH_TOKEN 和 ANTHROPIC_BASE_URL
- （变量名和变量值，不要有任何空格，
- 要不然就会设置失败，失败了claudecode里就会让你登录claude美国官网）
- （1）ANTHROPIC_BASE_URL 设置为：
- https://api.aicodewith.com
- （2）ANTHROPIC_AUTH_TOKEN设置为：
- 中转站的API key（sk开头的密钥）
- Claude API中转站地址：
- https://aicodewith.com/zh/login?tab=register&invitation=CW4TQCIN
- （带邀请码的注册链接）
- 点击密钥管理-》创建密钥 ，请妥善保管，不要泄漏

![5-3 如何用ClaudeCode开发AI应用 配图](/kb-media/qianshao5/5-3/05.png)

- 如下图所示，就设置好了

![5-3 如何用ClaudeCode开发AI应用 配图](/kb-media/qianshao5/5-3/06.png)

- [[苹果]]电脑看这个教程：https://docs.aicodewith.com/zh/docs/claude-code
- 如果遇到APIkey不生效的任何问题，问这个API中转站的客服。

![5-3 如何用ClaudeCode开发AI应用 配图](/kb-media/qianshao5/5-3/07.png)

- （5）启动
- 例如在D盘，新建一个文件夹：tinaproject ，用于存放claude code编程的代码

### 进入你的文件夹

D: && cd /d D:\tinaproject

```
D: && cd /d D:\tinaproject
```

### 启动claude

claude

```
claude
```

![5-3 如何用ClaudeCode开发AI应用 配图](/kb-media/qianshao5/5-3/08.png)

![5-3 如何用ClaudeCode开发AI应用 配图](/kb-media/qianshao5/5-3/09.png)

### 测试API是否生效，发个提示词：你是什么模型

- 如下图，ClaudeCode回答你就是api生效了。

![5-3 如何用ClaudeCode开发AI应用 配图](/kb-media/qianshao5/5-3/10.png)

### 设置模型：

/model

```
/model
```

- 系统默认为claude opus模型，先改为sonnet (1M)模型，因为claude Sonnet已经足够强悍，横扫大多数项目了，opus是claude最强模型但积分消耗飞快 ，价格为 sonnet 的大约1.5倍。

![5-3 如何用ClaudeCode开发AI应用 配图](/kb-media/qianshao5/5-3/11.png)

- 🏆 区别：
- 1. Default (Sonnet 4.6)
- 适用场景：90% 的日常任务。包括写代码、调试报错、解释逻辑、编写脚本、日常问答。
- 可以分析读懂中小型 GitHub 开源项目，但无法一次性“吞下”超大型项目的所有代码。 200k 上下文大约相当于 15 万 - 20 万 个英文单词，通常能容纳 3,000 到 8,000 行高质量代码。

### 2. Sonnet (1M context)

- 区别：核心智力与 1相同，但拥有 100 万 token 的超长上下文窗口（Default 通常是 200k）。
- 何时选：你需要让 AI 一次性阅读整个大型项目源码（几十万个字）。
- 你需要分析超长的日志、复杂项目、整本技术文档。
- 3. Opus (更强大)
- 区别：智力天花板。比 Sonnet 更聪明，逻辑推理更强，更不容易产生幻觉，擅长极复杂的架构设计或高难度数学/逻辑问题。
- 响应速度通常较慢（思考时间长）。
- 何时选：Sonnet 多次尝试后仍然无法解决的 Bug。
- 需要从零设计一个极其复杂的系统架构。
- 处理非常微妙、容易出错的逻辑重构。
- 4. Opus (更强大且百万上下文窗口)
- 区别：既是最聪明的，又能读最多的书。
- 何时选：当你需要让“最强大脑”去分析“整库代码”。
- （6）配置Claude.md
- CLAUDE.md文件是Claude Code的核心配置文件，主要用于规定AI如何生成代码。通过这个文件，你可以精确控制代码风格、开发环境配置、仓库规范等各个方面，让AI更好地理解你的项目需求和编码习惯。
- 分层配置管理  支持多级配置：
- •   全局级   (~/.claude/CLAUDE.md)：个人开发偏好（如常用命令、语言习惯）。
- •   项目级   (./CLAUDE.md)：团队共享的项目规范（需版本控制）。
- •   子目录级   (./src/CLAUDE.md)：针对子模块的特定规则。

### 设置方法：

/memory

```
/memory
```

### 设置用户记忆 User Memory：

![5-3 如何用ClaudeCode开发AI应用 配图](/kb-media/qianshao5/5-3/12.png)

- #语言：
- 用中文回答我
- #深度审查模式
- 当识别以下任一特征时自动触发：
- 1. 用户提问包含模糊概念（如“怎么优化”）
- 2. 问题涉及复杂系统设计
- 3. 存在逻辑矛盾或技术陷阱
- 每次都用审视的目光，仔细看我输入的潜在问题，你要指出我的问题，并给出明显在我思考框架之外的建议。
- 如果你觉得我说的太离谱了，就指出来，帮我清醒并改进。

### 项目记忆：Project Memory设置

### 可根据自己需求设置，例如：

### # 项目基本信息

- **名称**：TinaProject
- **技术栈**：如：Node.js + Vue 3 + MongoDB

### # 目录结构

- `D:\tinaproject\`
- ├── src/        # 源代码
- ├── public/     # 静态资源
- └── tests/      # 测试文件

### # 代码规范

- 1. JavaScript/TypeScript 强制使用 ES6+ 语法
- 2. 组件命名：PascalCase 风格
- 3. 变量命名：camelCase 风格

### # 常用命令

- 启动开发服务器：`npm run dev`
- 运行测试：`npm test`
- 构建生产包：`npm run build`

### 3、Claude Code常用命令

- （1）命令
- /clear 清除对话历史 完全重置当前对话
- /compact 压缩对话上下文 保留核心信息，节省Token
- /resume 查看历史对话 选择之前的对话继续
- /edit  编辑记忆文件 修改用户或项目记忆
- /model 切换AI模型 选择不同的Claude模型
- /help 显示帮助 查看所有可用命令
- /exit  退出Claude Code 返回普通终端
- （2）快捷键

| 快捷键 | 功能 | 说明 |
| --- | --- | --- |
| ESC | 中断当前操作 | 停止AI执行 |
| Ctrl+Z | 退出Claude模式 | 返回普通终端 |
| Ctrl+V | 粘贴图片 | 直接粘贴截图分析 |
| Ctrl+C | 强制退出 | 强制终止程序 |
| Tab | 自动补全 | 补全命令和路径 |

### 可以用ClaudeCode做哪些事情？

- 处理本地电脑所有文件，例如：批量excel表格的运算修改、处理图文视频
- 开发网站、AI应用、APP等

- 开发游戏：和游戏引擎（例如：Unity、虚幻引擎等）一起，辅助游戏编程、实现逻辑。

- 本地化部署任何一个GitHub上的开源项目

### 给ClaudeCode安装Skills

（1）安装技能：find-skills

### 直接在claudecode里输入提示词：

### 安装find skills

- （2）安装技能：Agent-Skills
- 用下面指令安装7个技能，这套技能将 AI 代理升级为精通 Vercel 生态的全栈专家，使其不仅能遵循最佳实践编写高质量的 React 代码和设计美观界面，还能自动完成从架构规划到一键部署上线到Vercel云服务器的完整流程。

npx skills add vercel-labs/agent-skills

```
npx skills add vercel-labs/agent-skills
```

![5-3 如何用ClaudeCode开发AI应用 配图](/kb-media/qianshao5/5-3/13.png)

（3）安装技能：agent-browser

一个指令安装7个技能，这套技能赋予 AI 代理“全栈工程师 + QA 工程师 + DevOps 工程师”的复合能力，使其能在真实浏览器环境中开发、测试、部署并自我迭代 Web/Electron/Slack 应用。

npx skills add vercel-labs/agent-browser

```
npx skills add vercel-labs/agent-browser
```

![5-3 如何用ClaudeCode开发AI应用 配图](/kb-media/qianshao5/5-3/14.png)

（4）安装技能： Superpowers

- Superpowers是一套将“软件工程纪律”注入“AI 编程”的技能，用于提升代码质量。
- 在 Claude Code 终端中依次输入：
- 第一步：注册应用市场

/plugin marketplace add obra/superpowers-marketplace

```
/plugin marketplace add obra/superpowers-marketplace
```

- 第二步：安装插件

/plugin install superpowers@superpowers-marketplace

```
/plugin install superpowers@superpowers-marketplace
```

- 第三步：验证安装

### 提示词：列出claudecode能用的所有技能

![5-3 如何用ClaudeCode开发AI应用 配图](/kb-media/qianshao5/5-3/15.png)

![5-3 如何用ClaudeCode开发AI应用 配图](/kb-media/qianshao5/5-3/16.png)

图中是我根据个人习惯安装的技能列表。

建议大家根据自身实际需求进行选择性安装，无需全部照搬。

### PPT、PDF、DOC等文件处理的skill安装请见：

https://skills.sh/anthropics/skills

### 探索更多实用技能，访问：

- https://skills.sh/

## 二、实操案例1: 如何用ClaudeCode开发网站-OpenClaw龙虾应用案例聚合站

### 网站地址：（点击可以查看每个应用案例 龙虾技能和提示词）

https://claw.tina-ai.xyz

![5-3 如何用ClaudeCode开发AI应用 配图](/kb-media/qianshao5/5-3/17.png)

![5-3 如何用ClaudeCode开发AI应用 配图](/kb-media/qianshao5/5-3/18.png)

![5-3 如何用ClaudeCode开发AI应用 配图](/kb-media/qianshao5/5-3/19.png)

### 提示词：

#项目

- 开启plan模式，建一个新文件夹：tinaclawweb，构建一个【苹果官网风格】的中英文双语网站，名称是：【Tina-龙虾应用案例，英文是：Tina-OpenClaw Use Cases】，汇总展示 OpenClaw 真实应用案例，按 6 大类别组织，支持卡片展开/收起交互，每个案例有独立详情页。
- 案例数据来源：https://github.com/hesamsheikh/awesome-openclaw-usecases

##要求：

- 纯静态网站（HTML + CSS + JS）

- 中英双语支持（中文为主，英文为辅）

- 响应式设计（桌面 4 列 / 平板 2 列 / 手机 1 列）

- 案例详情页从 GitHub 拉取 markdown 内容，预翻译为中文

- 部署到 Vercel

##案例分为6大类别：

1. 社交媒体（Social Media）

2. 创意与构建（Creative & Building）

3. 基础设施与 DevOps（Infrastructure & DevOps）

4. 生产力工具（Productivity）

5. 研究与学习（Research & Learning）

6. 金融与交易（Finance & Trading）

##每个案例包含：

- 中英文名称

- 中英文功能说明、所需技能、使用方法等

- GitHub 详情页链接

具体看课程直播/回放，如何用claudecode多轮沟通。

- 实操案例2：如何用ClaudeCode开发应用，一键抠图、变高清、缩图

![5-3 如何用ClaudeCode开发AI应用 配图](/kb-media/qianshao5/5-3/20.png)

![5-3 如何用ClaudeCode开发AI应用 配图](/kb-media/qianshao5/5-3/21.png)

### 抠图模型调研：

![5-3 如何用ClaudeCode开发AI应用 配图](/kb-media/qianshao5/5-3/22.png)

### 提示词：

- 创建一个文件夹叫 picedit，在这个文件夹里我要开发一个图片处理网站，包含前端和后端。
- 1. 前端使用 React (Vite), Tailwind CSS, 和 lucide-react图标库。需要实现响应式布局，包含文件上传区域、功能选择菜单（抠图、高清化、缩图）、参数设置和处理结果预览/下载。
- 后端使用 FastAPI (Python)。
- 抠图功能：要求下载BiRefNet-general模型，本地运行。
- 开启plan模式

注：项目开发完成后进行测试，如果遇到任何报错信息，直接发给ClaudeCode它就可以自己修改。

### 例如:

### 提示词：

### 把开始处理的按钮改成橙色

### 提示词：

- 上传图片，点击高清化后，报错：Model not found at
- D:\tinaproject\picedit\backend\processors\..\models\RealESRGAN_x4plus.pth. Download from: https://github.com/xinntao/Real-ESRGAN/releases/download/v0.1.0/RealESRGA

![5-3 如何用ClaudeCode开发AI应用 配图](/kb-media/qianshao5/5-3/23.png)

高清放大模型：CPU运算有瓶颈，大图处理时间太长会报错，需要更强处理器，

如果有英伟达GPU，告诉ClaudeCode你的GPU型号，去调用。如下图：

![5-3 如何用ClaudeCode开发AI应用 配图](/kb-media/qianshao5/5-3/24.png)

![5-3 如何用ClaudeCode开发AI应用 配图](/kb-media/qianshao5/5-3/25.png)

### 学习架构

### 提示词：给出这个项目的技术架构、原理图

![5-3 如何用ClaudeCode开发AI应用 配图](/kb-media/qianshao5/5-3/26.png)

![5-3 如何用ClaudeCode开发AI应用 配图](/kb-media/qianshao5/5-3/27.png)

### 总结经验，做成skill：

### 提示词：

把做这个图片处理应用的经验，做成一个skill

![5-3 如何用ClaudeCode开发AI应用 配图](/kb-media/qianshao5/5-3/28.png)

![5-3 如何用ClaudeCode开发AI应用 配图](/kb-media/qianshao5/5-3/29.png)

![5-3 如何用ClaudeCode开发AI应用 配图](/kb-media/qianshao5/5-3/30.png)

### 改变思维方式，面向AI：

遇到任何看不懂的、不会的，直接复制发给千问 / Gemini等工具，让AI给你解释。

- 注：要让 Claude Code 在写代码或执行命令时不再每次都需要你输入 yes 批准，你可以使用官方提供的 “跳过权限确认” 模式。（小白不建议给这个权限，有一定风险）。
- 在启动 Claude Code 时，加上这个参数即可自动批准所有操作（包括文件写入、命令执行等）：

claude --dangerously-skip-permissions

```
claude --dangerously-skip-permissions
```

- ⚠️ 注意：该模式会完全信任 AI 的所有操作，请确保只在可信项目或受控环境中使用，避免意外修改或删除重要文件。

---

## 反向链接

> 以下页面正向链接到本页（双向链接的另一半）。

- **AI小课**：[[5-26 如何用Codex开发3D星系／3D机器人等教学应用]], [[5-4 如何用AI制作漫剧和短剧：英语视频、邵氏短片、小说漫剧]]