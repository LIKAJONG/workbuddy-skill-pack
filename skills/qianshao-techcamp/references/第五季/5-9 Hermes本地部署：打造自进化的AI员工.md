# 通过 Homebrew 安装 Node.jsbrew install node# 验证安装node --version# 验证安装npm（Node.js 的包管理器）npm --version

> 来源：前哨科技特训营（王煜全）· AI 小课要点 + 逐字稿提取。

## 本目录相邻

- 上一篇：[[5-8 如何用AI为工作降本增效：自动做海报、分镜图、PPT、播客、旅游攻略等]]
- 下一篇：[[前哨AI小课第五季]]

## 全文


> 系列：前哨AI小课 · 第五季（共 26 讲）
> 讲次：5-9 · 直播日期：2026-05-03
> 来源：前哨科技特训营 · AI小课（讲师 & 制作人 Tina，创新地图 VP）
> 索引：[[前哨AI小课第五季]]
> 整理：由《2026.8.30-【前哨AI小课】第五季要点总结.docx》转换，图文均来自原稿

---

## 【主要内容】

### Hermes与OpenClaw的区别

### Hermes如何实现自进化的

### 如何本地部署和配置Hermes

### Hermes应用实操案例：

### 自动剪视频、做数学动画、做网站等

## 【直播/回放地址】

https://apps2x1w9ld7667.h5.xiaoeknow.com/v4/course/alive/l_69f08731e4b0694c350152ca?app_id=apps2X1w9ld7667&alive_mode=0&pro_id=p_69a525f9e4b0694c5b905323&type=2

## 【课前准备】

- 科学上网
- 本地部署，电脑最低要求：

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/01.png)

- [[苹果]]提前HomeBrew软件

（不会安装的看本节课要点文档）

### Hermes与OpenClaw的区别

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/02.png)

### Hermes Agent是什么，核心优势是什么？

如果把AI智能体比作员工，OpenClaw就像一个执行力超强的管家。你给它明确的指令，它干活非常利索，生态里也有很多现成的技能可以用。但它有一个致命的短板——“金鱼记忆”。你上周教它怎么处理报表，这周再让它做，你还得从头教一遍。

而Hermes则是一个会动脑子的学徒。它最核心的差异化优势就是“自进化”。

它不仅能干活，还能从每一次任务中总结经验。比如你让它写个脚本，中间出了个Bug你纠正了它，任务完成后，Hermes会自动把“这个坑是怎么踩的、怎么修好的”写成一份专属的技能文件。下次再遇到类似任务，它直接调用经验，连Token消耗都能大幅降低。

Hermes Agent：Hermes 继承了 OpenClaw 的优秀基因，但进行了全面的架构升级。

### 核心优势在于：

- 三层记忆系统：短期记忆（会话上下文）+ 持久记忆（SQLite 全文检索）+ Skill 级记忆（跨会话知识沉淀）。这让 Hermes 拥有了真正的"长期记忆"能力。
- 自主技能创建：Hermes 不仅能执行预定义的技能，还能在运行过程中自动创建新技能，并让这些技能自我进化。
- 按需检索：不是把所有记忆都塞进上下文，而是根据当前任务的需求，智能地从记忆库中检索相关信息。
- 用户建模：Hermes 会为每个用户建立独立的画像模型，记录你的偏好、习惯、工作模式，从而实现真正的"个性化"。

Hermes和 AutoGPT、MetaGPT 等框架的区别是什么？

Hermes 属于"AI Agent 框架"这个大家族。在这个家族里，还有很多知名的成员：AutoGPT、BabyAGI、MetaGPT、CrewAI、AutoGen、LangGraph 等等。Hermes 和它们有什么不同？

AutoGPT：这是 Agent 领域的"开山鼻祖"之一。它的核心思想是给 AI 一个目标，然后让 AI 自己分解任务、执行、反思、再执行，循环往复直到完成。AutoGPT 开创了很多 Agent 设计的先河，但它的问题也很明显：容易陷入"思考循环"（反复思考但不动手）、任务分解质量不稳定、缺乏有效的记忆管理机制。

MetaGPT：这个框架的灵感来自软件公司的组织架构。它模拟了一个完整的软件开发团队——产品经理写 PRD、架构师设计系统、工程师写代码、测试员测 Bug。多个 AI 角色协作完成一个复杂任务。这个想法很酷，但它主要面向软件开发场景，对于非开发任务（比如投研、内容创作、客服）的适配性有限。

CrewAI：这是一个更轻量级的多 Agent 框架。你可以快速组建一个"团队"，给每个成员分配角色和任务。它的优点是简单上手快，缺点是功能相对基础，缺乏深度定制和自学习能力。

LangGraph：这是 LangChain 团队推出的 Agent 编排框架。它用"图"的方式来设计 Agent 的工作流程，非常适合构建复杂、确定性的业务流程。它的学习曲线比较陡峭，更适合有 LangChain 经验的开发者。

OpenClaw：这是 Hermes 的"前辈"，OpenClaw 在 2025 年达到了 309k Stars 的惊人成绩，是 GitHub 上最受欢迎的 Agent 项目之一。但它在架构上存在一些局限性——尤其是在记忆管理和技能进化方面——这些局限性促使了 Hermes 的诞生。

### Hermes如何实现自进化的

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/03.png)

### 学习（Learning）

Hermes 有一个核心的自学习闭环。每次交互结束后，系统会分析：

- 这次任务完成得怎么样？
- 用户的反馈是什么？（满意/不满意/需要修改）
- 有哪些经验可以沉淀下来？
- 有没有新的模式需要记录？

这些分析结果会被存入记忆系统，成为 Hermes 的"经验"。下次遇到类似情况，它会基于这些经验做出更好的决策。

### 进化（Evolution）

学习是"积累知识"，进化是"升级能力"。Hermes 的技能系统支持自我进化：

- 它能根据你的使用模式，自动创建新的技能
- 它能分析技能的使用效果，自动优化技能的实现
- 它能从社区共享的技能库中学习，吸收最佳实践

"自学习"和"自我进化"是 Hermes 最独特的能力，但也是新手最容易误解的概念。它不是说 Hermes 会变得像人类一样"聪明"，而是说它会变得越来越"适合你"。它不会突然学会你从来没提过的东西，但它会把跟你交互过程中积累的经验，转化成更高效、更精准的服务。

### Hermes五层架构：

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/04.png)

### Hermes记忆系统：

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/05.png)

### 如何本地部署和配置Hermes

### 电脑最低配置

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/06.png)

必须能够科学上网，可以访问GitHub等AI开源社区。

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/07.png)

### 安装前检查：

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/08.png)

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/09.png)

### 2、本地部署 (以苹果系统为例)

macOS 是 Hermes 开发团队主要使用的操作系统，因此 macOS 上的安装体验通常是最顺畅的。

### 第一步：安装、更新 Homebrew

Homebrew 是 macOS 上最流行的包管理器，相当于 macOS 的「应用商店」。它让你可以用简单的命令安装各种软件，而不需要去官网下载安装包。

### 安装 Homebrew：

打开终端（Terminal），复制粘贴以下命令，按回车执行：

/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

```
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

注意

安装 Homebrew 需要输入你的 macOS 用户密码（输入时不会显示字符，这是正常的）。安装过程可能需要半小时以上，取决于你的网络速度。如果下载速度很慢，建议先配置好科学上网再执行。

- 检查是否已安装 Homebrew：

brew --version

```
brew --version
```

- 如果返回类似 Homebrew 5.x.x 的版本号，说明已经安装。如果提示命令不存在，则需要安装。

更新 Homebrew（如你之前已安装）：

brew update

```
brew update
```

### 升级所有安装的软件包

brew upgrade

```
brew upgrade
```

### 第二步：安装各种前置软件

### 安装python

brew install python#验证是否成功python3 --version

```
brew install python
#验证是否成功
python3 --version
```

安装Node.js v22

# 通过 Homebrew 安装 Node.jsbrew install node# 验证安装node --version# 验证安装npm（Node.js 的包管理器）npm --version

```

# 通过 Homebrew 安装 Node.js
brew install node

# 验证安装
node --version

# 验证安装npm（Node.js 的包管理器）
npm --version
```

### 安装Git

# 安装/更新 Gitbrew install git# 验证git --version

```

# 安装/更新 Git
brew install git

# 验证
git --version
```

### 第三步：安装Hermes（大概10分钟）

curl -fsSL https://hermes-agent.nousresearch.com/install.sh | sh

```
curl -fsSL https://hermes-agent.nousresearch.com/install.sh | sh
```

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/10.png)

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/11.png)

Hermes 会自动启动 Quick Setup 向导。这个向导就像是新手机的「开机设置」，会引导你完成最核心的几项配置。

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/12.png)

你也可以随时通过 hermes setup 命令重新运行配置向导。

比如你换了新的 API Key，或者想切换默认模型，都可以用这个命令重新配置。

准备AI大模型的API key，普通体验推荐DeepSeek（性价比高，100万token 1元）

开发复杂项目，推荐用前沿模型（Claude Sonnet/Opus4.7、GPT-5）

### DeepSeek API Key 获取：

- 访问 https://platform.deepseek.com/
- 点击右上角「登录」，用手机号或邮箱注册
- 登录后进入「API Keys」页面
- 点击「创建 API Key」
- 复制生成的 Key（以 sk- 开头）

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/13.png)

复制apikey，直接command+v 粘贴，然后回车（屏幕不显示key）

### 如下图，选择deepseek V4最新模型

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/14.png)

### 接下来配置IM即时通讯软件：

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/15.png)

### 如下图是对接微信：

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/16.png)

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/17.png)

### 安装完成，启动hermes：

hermes

```
hermes
```

### 检查安装是否正常：

hermes doctor

```
hermes doctor
```

### 如果想重新运行配置向导：

hermes setup

```
hermes setup
```

注：如果运行hermes doctor显示deepseek API报错，

解决方式：把报错信息发给千问 会指导你解决。

我的电脑是这样解决的：（每个人电脑可能不同，直接问千问或gemini）

用VScode打开配置文件

code ~/.hermes/config.yaml

```
code ~/.hermes/config.yaml
```

打开后，所有内容全部删除，然后复制粘贴以下代码块。这段代码修正了 URL，并添加了API Key 配置位置。

model:  default: deepseek-v4-pro  provider: deepseek  # 修正了 Base URL（去掉了末尾多余的字符）  base_url: https://api.deepseek.com/v1 providers:  deepseek:    # 在这里填入你的 DeepSeek API Key    api_key: sk-替换成你的实际APIkey agent:  max_turns: 90  gateway_timeout: 1800  restart_drain_timeout: 60  api_max_retries: 3  tool_use_enforcement: auto  gateway_timeout_warning: 900  gateway_auto_continue_freshness: 3600  image_input_mode: auto  verbose: false  reasoning_effort: medium  personalities:    helpful: You are a helpful, friendly AI assistant.    concise: You are a concise assistant. Keep responses brief and to the point.

```
model:
default: deepseek-v4-pro
provider: deepseek

# 修正了 Base URL（去掉了末尾多余的字符）
base_url: https://api.deepseek.com/v1
providers:
deepseek:

# 在这里填入你的 DeepSeek API Key
api_key: sk-替换成你的实际APIkey
agent:
max_turns: 90
gateway_timeout: 1800
restart_drain_timeout: 60
api_max_retries: 3
tool_use_enforcement: auto
gateway_timeout_warning: 900
gateway_auto_continue_freshness: 3600
image_input_mode: auto
verbose: false
reasoning_effort: medium
personalities:
helpful: You are a helpful, friendly AI assistant.
concise: You are a concise assistant. Keep responses brief and to the point.
```

### doctor检查正常后，启动hermes

### 启动hermes：

hermes

```
hermes
```

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/18.png)

### 发个问题，测试一下：

你好，请简单介绍一下你自己

```
你好，请简单介绍一下你自己
```

如果 Hermes 能正常回复，说明配置成功！

### 切换模型： /model

### 选择最新模型：deepseek V4 pro

（涉及编程任务选这个，普通聊天选chat模型）

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/19.png)

### 提示词：你能帮我做什么？

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/20.png)

### 常用命令：

| 命令 | 说明 |
| --- | --- |
| /new | 开始一个新的会话（生成新的会话 ID 并清空历史）。 |
| /reset | /new 的别名，功能相同。 |
| /clear | 清屏并开始新会话。 |
| /redraw | 强制重绘整个用户界面（用于修复终端显示错位问题）。 |
| /history | 显示当前的对话历史记录。 |
| /save | 将当前对话保存到文件。 |
| /retry | 重试上一条消息（重新发送给智能体处理）。 |
| /undo | 撤销最近一次用户与助手的交互（删除最后一条来回记录）。 |
| /title [名称] | 为当前会话设置标题（例如：/title 项目策划）。 |
| /branch [名称] | 从当前节点创建会话分支（用于探索不同的回答路径）。 |
| /fork [名称] | /branch 的别名，功能相同。 |
| /compress [主题] | 手动压缩对话上下文，聚焦于指定主题以释放空间。 |

如何向Hermes提问？

### 好的提问 = 明确的任务 + 足够的上下文 + 输出格式要求

回答质量会提升一个档次，你提供的信息越完整，它给你的答案就越精准。

### 列出所有技能：

hermes skills list

```
hermes skills list
```

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/21.png)

### 初始化：

1、你叫我Tina，2、你叫TinaHermes。3、你是高级智能编码助手与自动化执行智能体。4、专业高效型。请直接给出结论、代码或解决方案，少用寒暄，逻辑要严密。5、Emoji签名用⚡️图标。把以上内容写入soul.md

### SOUL.md 的功能：

- 对 Hermes 来说 = 它的角色剧本和表演指南
- 对你来说 = 一次编写，永久生效的「系统提示词」
- 对对话来说 = 决定 Agent 语气、风格和能力的底层配置

Hermes 和技能更新：（每周检查并更新一次）

hermes updatehermes skills update

```
hermes update
hermes skills update
```

### Hermes连接上微信：

### 提示词：

把hermes连接上微信

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/22.png)

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/23.png)

hermes gateway setup

```
hermes gateway setup
```

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/24.png)

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/25.png)

输入y，然后拿出手机扫二维码，授权就可以用微信远程控制hermes干活了

### 然后权限设置如下图：

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/26.png)

在配置 Hermes 连接微信时，选择授权方式需权衡安全性和便利性，推荐选择第一项“Use DM pairing approval (recommended)”。

这个选项是官方推荐的，也是安全性最高的方式。它要求每次有新的微信用户想要与 Hermes 对话时，都必须通过配对码进行授权，可以有效防止陌生人随意调用你的 Hermes 服务，避免资源被滥用或产生不必要的风险。

其他选项虽然方便，但存在安全隐患：

- “Allow all direct messages”：允许所有微信用户直接对话，完全开放，容易被滥用。
- “Only allow listed user IDs”：只允许预设的微信用户 ID 对话，适合小范围固定用户，但需要手动维护白名单。
- “Disable direct messages”：禁用私信，仅支持群聊或特定场景，功能受限。

因此，选择第一项，在后续使用中，当有微信用户首次联系 Hermes 时，你会在 Hermes 的对话框中收到配对码，通过命令 hermes pairing approve weixin <配对码> 手动批准即可，既安全又灵活。

### 接下来是微信群权限：（根据需求设）

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/27.png)

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/28.png)

### 如上图，输入：Y

接收通知：Hermes 会把你的微信当作“主频道”。这意味着如果有系统通知、报错信息或者你无法即时回复的消息，Hermes 都会直接发到你的微信上。

方便管理：这样设置后，你的微信既是“遥控器”也是“显示器”，不需要去查日志文件就能知道 Hermes 的运行状态。

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/29.png)

选择done完成。

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/30.png)

输入y

后台运行：如果不选这个，当你关闭当前的终端窗口时，Hermes 也会跟着停止运行。选了之后，它会在后台默默运行，不会占用你的终端界面。

开机自启：设置为服务后，每次重启电脑，Hermes 会自动启动，不用你每次都手动去敲命令。

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/31.png)

### 接下来在微信里提问：

### 你是谁？

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/32.jpg)

然后复制配对码，图中最后一句话 粘贴给hermes，即可使用了。

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/33.png)

在hermes里输入：请重启Gateway，然后在微信里发消息即可。

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/34.jpg)

其他的IM软件：用同样的方法设置，

包括：飞书、telegram 、QQ、Discord等都可以连接。

### Hermes智能体应用实操案例

### 实操案例：用Hermes自动剪视频

提示词：帮我剪这个视频，剪掉啰嗦的地方，让节奏紧凑，适合抖音短视频。

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/35.jpg)

它会自动安装whisper等，自动剪辑视频。

如下图，hermes不仅剪辑了视频，还自己创建了剪辑视频的skill技能。

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/36.jpg)

### 实操案例：用Hermes生成数学动画 / 知识类动画

### Tina-梯度下降数学视频1.mp4

### 第一步：安装技能

提示词：安装数学动画技能 Manim

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/37.png)

### 开始执行数学动画任务

### 提示词：

帮我生成一个解释transformer架构的动画。

⚠️ 注：首次做数学动画任务，要花比较长的时间，但第一次完成任务后，会自动学习并生成skills，以后再做类似任务，Hermes就会了。提示词：总结这次经验，写入skill

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/38.png)

除了 74 个内置技能，Hermes 还提供了 44 个官方可选技能（Official Skills）。这些技能由 Nous Research 团队维护，质量与内置技能相当，但因为体积较大或依赖特定环境，没有默认安装。

### 主要类别：

- 开发工具类（15个）：如 manim（数学动画）、jupyter-helper（Notebook 辅助）、database-query（数据库查询）
- DevOps 类（10个）：如 docker-compose-gen、kubernetes-deploy、terraform-check
- 数据分析类（8个）：如 pandas-helper、matplotlib-guide、sql-optimizer
- 内容创作类（6个）：如 slide-generator、chart-creator、diagram-maker
- 安全类（5个）：如 penetration-test、compliance-check、incident-response

### 实操案例：用Hermes自动做网站

成品效果（Deepseek V4 pro 需要修改几次bug）：

https://tinaclawweb-kappa.vercel.app

### 对比之前用claudecode做的网站：

https://claw.tina-ai.xyz

### 提示词：

- 建一个新文件夹：tinaclawweb，构建一个【苹果官网风格】的中英文双语网站，名称是：【Tina-龙虾应用案例，英文是：Tina-OpenClaw Use Cases】，汇总展示 OpenClaw 真实应用案例，按 6 大类别组织，支持卡片展开/收起交互，每个案例有独立详情页。
- 案例数据来源：https://github.com/hesamsheikh/awesome-openclaw-usecases
- ##要求：
- 纯静态网站（HTML + CSS + JS）
- 中英双语支持（中文为主，英文为辅）
- 响应式设计（桌面 4 列 / 平板 2 列 / 手机 1 列）
- 案例详情页从 GitHub 拉取 markdown 内容，预翻译为中文
- 部署到 Vercel
- ##案例分为6大类别：
- 1. 社交媒体（Social Media）
- 2. 创意与构建（Creative & Building）
- 3. 基础设施与 DevOps（Infrastructure & DevOps）
- 4. 生产力工具（Productivity）
- 5. 研究与学习（Research & Learning）
- 6. 金融与交易（Finance & Trading）
- ##每个案例包含：
- 中英文名称
- 中英文功能说明、所需技能、使用方法等
- GitHub 详情页链接

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/39.png)

### 提示词：

我在浏览器已经登陆了vercel账号，你可以继续了

![5-9 Hermes本地部署：打造自进化的AI员工 配图](/kb-media/qianshao5/5-9/40.png)

### 4、股票跟踪、比特币全天盯盘和舆情分析

### 提示词：

- 启动股票监控任务。
- 监控标的：地平线、黑芝麻智能、中芯国际、MiniMax、特斯拉 (TSLA)、 英伟达 (NVDA.US)、Roblox、Coinbase、Robinhood
- 预警规则：
- 任意股票跌幅超过 3% 时，立即报警。
- 任意股票涨幅超过 5% 时，立即报警。
- 检查频率：每4小时一次。
- 请在【微信】中以美观的卡片形式推送报警信息，并附带该股票最近一条相关新闻标题。

---

## 反向链接

> 以下页面正向链接到本页（双向链接的另一半）。

- **AI小课**：[[5-8 如何用AI为工作降本增效：自动做海报、分镜图、PPT、播客、旅游攻略等]], [[前哨AI小课第五季]], [[5-8 如何用AI为工作降本增效：自动做海报、分镜图、PPT、播客、旅游攻略等]], [[5.3 如何用ClaudeCode开发AI应用]]