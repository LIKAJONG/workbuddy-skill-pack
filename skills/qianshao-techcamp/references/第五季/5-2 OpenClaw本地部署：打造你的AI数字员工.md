# 5-2 OpenClaw本地部署：打造你的AI数字员工

> 来源：前哨科技特训营（王煜全）· AI 小课要点 + 逐字稿提取。

## 本目录相邻

- 上一篇：[[5-19 如何用Codex开发AI拍照姿势助手]]
- 下一篇：[[5-20 如何用Codex剪视频／写公文／做PPT]]

## 全文


> 系列：前哨AI小课 · 第五季（共 26 讲）
> 讲次：5-2 · 直播日期：2026-03-15
> 来源：前哨科技特训营 · AI小课（讲师 & 制作人 Tina，创新地图 VP）
> 索引：[[前哨AI小课第五季]]
> 整理：由《2026.8.30-【前哨AI小课】第五季要点总结.docx》转换，图文均来自原稿

---

## 【主要内容】

## 一、如何本地化部署OpenClaw:Macmini为例

## 二、安装生产力工具：ClaudeCode（[[苹果]]电脑）

- 实操案例1：批量数据处理与文档工程

### 实操案例2：股票、比特币跟踪和舆情分析

### 实操案例3: 小红书消费趋势分析、饮料行业竞品分析

- 实操案例4: 分析基于OpenClaw的创业公司营收情况
- OpenClaw 生态系统商业分析报告

### 如何彻底卸载OpenClaw

## 【直播/回放地址】

- https://apps2x1w9ld7667.h5.xet.citv.cn/v4/course/alive/l_69ae625ce4b0694c5b9587de?app_id=apps2X1w9ld7667&alive_mode=0&pro_id=p_69a525f9e4b0694c5b905323&type=2

### 🔥OpenClaw 本地部署必看

关于本地部署，【先明确自己的应用场景，不要盲目配电脑】

1️⃣ 想钻研技术、探索 AI 能力上限愿意花大量时间折腾技术 → 才需要本地部署（第二讲）

2️⃣ 想工作降本增效，只需学好 ClaudeCode 智能体（第三讲起）就能快速做 AI 工具，服务个人&企业。

3️⃣ 只想做 AI 视频 / 短剧 / 漫剧直接学后面对应课程。

✅ 一句话总结：技术探索党玩本地龙虾，效率党直接用 ClaudeCode。

## 【本地部署OpenClaw准备】

### 单独电脑

目前openclaw还是个实验型项目，不安全也不完善，必须用单独电脑，单独Apple ID，隔离一切隐私信息、账号信息、敏感文件。

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/01.jpg)

### 科学上网：必备

本地部署养龙虾，需要不断给他改进建议、配置新工具、上github找新技能，需要在不断执行任务中帮它进化。如果不能科学看世界，做不了。

### 大模型API：

想要获得高质量的执行效果，需要配超强大脑。用Claude 、GPT系列模型。（用不了claude模型的，用minimax）

我目前使用 Claude Sonnet模型，中转站API，每天Token花费大约 50 人民币以内，具体会随任务量略有浮动。

【海外用户】美国用户直接官网买api：

https://www.anthropic.com/

【中国用户包括香港等】即使用科学上网，也会经常被Claude封号，

### 建议用Claude中转站API：

https://aicodewith.com/zh/login?tab=register&invitation=CW4TQCIN

### 安装 Node.js

（1）Mac苹果电脑

第一步：在 macOS 上安装 Homebrew（通常被称为“macOS 缺失的包管理器”）

地址：https://brew.sh/

点击复制按钮，把指令复制下来。粘贴到终端里运行。

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/02.png)

### 第二步：打开终端 (Terminal)

按下 Command + Space 打开 Spotlight 搜索，输入 Terminal 并回车。

或 在“应用程序” -> “实用工具”文件夹中找到“终端”。

### 第三步：运行安装脚本 安装nodejs

复制以下安装命令，粘贴到终端中按回车键执行：

brew install node

```
brew install node
```

安装完成后，会有类似字样：node 25.7.0 is already installed

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/03.png)

使用下面的命令，验证安装，如果出现版本号，就说明 nodejs 安装成功。

node --version

```
node --version
```

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/04.png)

（2）Windows电脑

### Nodejs下载地址：

https://nodejs.org/en/download

下载并安装 LTS 版本。

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/05.png)

直接点击下一步即可，不会安装的问千问/豆包。

### 如何本地化部署OpenClaw:Macmini为例

### 1、安装

在 终端 中执行：

npm install -g openclaw@latest

```
npm install -g openclaw@latest
```

安装完成后，验证安装：

openclaw --version

```
openclaw --version
```

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/06.png)

### 2、配置大模型API

用Claude API中转站，需要先安装 AICodewith 插件

openclaw plugins install openclaw-aicodewith-auth

```
openclaw plugins install openclaw-aicodewith-auth
```

启用插件

openclaw plugins enable openclaw-aicodewith-auth

```
openclaw plugins enable openclaw-aicodewith-auth
```

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/07.png)

插件已经成功启用，并且 openclaw 自动帮你更新了配置文件。

接下来，需要重启Gateway：

openclaw gateway stop

```
openclaw gateway stop
```

openclaw gateway run

```
openclaw gateway run
```

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/08.png)

OpenClaw 的Gateway现在正在运行，并且已经加载了插件。这个终端窗口不要关闭。

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/09.png)

### 🦞 Gateway 的核心功能

- Gateway（网关） 是整个openclaw系统的超级交换机。

### 工作流程示例

假设你在飞书里对机器人说：“帮我检查当前目录的代码错误”。

- 飞书服务器 收到消息，通过 Webhook 转发给 OpenClaw Gateway。
- Gateway 收到请求，解析意图：“用户想要代码检查”。
- Gateway 调用 AI 模型，发提示词：“请分析当前目录代码...”。
- AI 模型 返回建议：“需要运行 npm lint”。
- Gateway 接收到建议，指挥 本地终端插件 在你的 Mac 上执行 npm lint 命令。
- Gateway 拿到执行结果（报错信息或成功提示）。
- Gateway 将最终结果格式化，发回给 飞书服务器。
- 飞书机器人 把结果展示给你。

刚才，运行的 openclaw gateway run 命令，就是启动了这台“超级交换机”。只要它停着，你的飞书机器人和本地自动化功能就全部瘫痪；只有它跑着，龙虾才能活。

### 接下来，配置Claude模型API：

新打开一个终端：运行认证命令

openclaw models auth login --provider aicodewith-claude --set-default

```
openclaw models auth login --provider aicodewith-claude --set-default
```

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/10.png)

粘贴API key，

中转站API key地址在：

https://aicodewith.com/zh/dashboard/api-keys （新建一个key）

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/11.png)

查看可用模型：

openclaw models list | grep aicodewith

```
openclaw models list | grep aicodewith
```

如下图，这个中转站可以用claude、GPT、Gemini模型。

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/12.png)

### OpenClaw 初始化配置

执行命令

openclaw onboard --install-daemon

```
openclaw onboard --install-daemon
```

告知风险页面如下，选择yes

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/13.png)

接下来选 QuickStart：

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/14.png)

选：使用已有配置

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/15.png)

选：skip跳过

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/16.png)

选择 aicodewith-claude，推荐使用 claude模型，工具调用能力最强、智商高

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/17.png)

选择claude sonnet 4.6模型，能力已够横扫大多数项目，不够的再换opus模型（比sonnet贵1.5倍左右）

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/18.png)

接下来配置channel，连接im，先跳过，稍后再设置。

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/19.png)

搜索引擎，选择Gemini -google搜索（谷歌的ai studio有免费额度），Brave原来是免费，现在改成收费了。

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/20.png)

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/21.png)

用Gmail登陆：Google AI Studio，新建一个key，粘贴到终端里即可。

https://aistudio.google.com

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/22.png)

### 接下来配置skills技能：

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/23.png)

技能选择：按上下键+按【空格】选择，多选。

必选：clawhub: 连接 OpenClaw 的技能社区，勾选以获取更新。

openai-whisper: 如果需要语音转文字功能，选这个（本地运行，隐私好）

nano-pdf: 如果需要快速读取 PDF 内容

gifgrep ：如果你经常处理 GIF图

其他的复制给千问、豆包，AI会逐个解释。

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/24.png)

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/25.png)

下一项，选择no。

goplaces 是用于查询地点、地图信息的技能，不太需要。如果需要得去申请API。

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/26.png)

生图工具：nanobanana API，选no，以后需要了再去配置

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/27.png)

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/28.png)

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/29.png)

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/30.png)

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/31.png)

按上下键+空格键 选中，hooks 全开：

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/32.png)

OpenClaw 安装配置流程的“Hooks（钩子）”设置界面，属于自动化功能模块，系统询问是否启用“自动触发行为”的环节。

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/33.png)

接下来，启动/激活你的机器人实例：

- Hatch in TUI (recommended) ：TUI = Text User Interface，即终端交互式界面。

### 第二个是web交互界面，根据自己需求选择

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/34.png)

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/35.png)

### 提示词： 请用中文和我对话

### 提示词：

1、你叫我Tina，2、你叫Claw。3、你是高级智能编码助手与自动化执行智能体。4、专业高效型。请直接给出结论、代码或解决方案，少用寒暄，逻辑要严密。5、Emoji签名用⚡️图标。

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/36.png)

## 二、安装生产力智能体：ClaudeCode

### 新开一个终端

- （1）确认自己电脑已经安装了 node.js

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

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/37.png)

- （3）验证安装是否成功

### 查看版本号

claude --version

```
claude --version
```

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/38.png)

- （4）设置claude API key

### 【海外用户】美国用户直接官网买api：

- https://www.anthropic.com/

### 配置系统环境变量：

### 变量名：ANTHROPIC_AUTH_TOKEN

### 变量值：sk-开头的你的API密钥

### 变量名：ANTHROPIC_BASE_URL

- 变量值：https://api.anthropic.com
- 【中国用户包括香港等】即使用科学上网，也会经常被Claude封号，

### 建议用Claude Code镜像API：

- https://aicodewith.com/zh/login?tab=register&invitation=CW4TQCIN （带邀请码的注册链接）

### 注册登录后，创建新密钥

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/39.png)

### 创建配置文件：

https://docs.aicodewith.com/zh/docs/claude-code

- （这段代码是一个 Shell 脚本，它的目的是快速配置 ClaudeCode，使其连接到中转站API 服务。）

### 把上面链接中获得的代码粘贴到终端里, 回车后，如下图：

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/40.png)

（5）运行ClaudeCode：

claude

```
claude
```

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/41.png)

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/42.png)

### 设置ClaudeCode用哪个模型：

### 输入：/model

推荐选择模型：Sonnet 1M （100 万 token 的超长上下文窗口）

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/43.png)

🏆 区别：

1. Default (Sonnet 4.6)

- 适用场景：90% 的日常任务。包括写代码、调试报错、解释逻辑、编写脚本、日常问答。
- 可以分析读懂中小型 GitHub 开源项目，但无法一次性“吞下”超大型项目的所有代码。 200k 上下文大约相当于 15 万 - 20 万 个英文单词，通常能容纳 3,000 到 8,000 行高质量代码。
- 特点：性价比最高：输入 $3 / 输出 $15 (每百万 token)。
- 速度与智能平衡：响应速度快，且智力足够处理复杂的编程任务。
- 默认设置：这是官方认为最适合大多数用户的模型。

### 2. Sonnet (1M context)

- 区别：核心智力与 1相同，但拥有 100 万 token 的超长上下文窗口（Default 通常是 200k）。
- 代价：价格 ($6/$22.50)。
- 何时选：你需要让 AI 一次性阅读整个大型项目源码（几十万个字）。
- 你需要分析超长的日志文件或大项目、整本技术文档。
- 注意：如果你只是普通对话，选这个浪费钱，因为 Default 的窗口通常也够用了。

3. Opus (最强大)

- 区别：智力天花板。比 Sonnet 更聪明，逻辑推理更强，更不容易产生幻觉，擅长极复杂的架构设计或高难度数学/逻辑问题。
- 代价：价格 ($5/$25)，且响应速度通常较慢（思考时间长）。
- 何时选：Sonnet 多次尝试后仍然无法解决的 Bug。
- 需要从零设计一个极其复杂的系统架构。
- 处理非常微妙、容易出错的逻辑重构。

4. Opus (1M context)

- 区别：既是最聪明的，又能读最多的书。
- 代价：最贵 ($10/$37.50)。
- 何时选：当你需要让“最强大脑”去分析“整库代码”。

（6）给ClaudeCode安装技能

### 安装技能： Superpowers

Superpowers是一套将“软件工程纪律”注入“AI 编程”的技能，用于提升代码质量。

在 Claude Code 终端中依次输入：

第一步：注册应用市场

/plugin marketplace add obra/superpowers-marketplace

```
/plugin marketplace add obra/superpowers-marketplace
```

第二步：安装插件

/plugin install superpowers@superpowers-marketplace

```
/plugin install superpowers@superpowers-marketplace
```

第三步：验证安装

### 提示词：列出我安装的所有技能

（7）用ClaudeCode给OpenClaw接入飞书

### 提示词：

我要给openclaw接入飞书机器人，让我可以通过飞书和openclaw相互交流

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/44.png)

然后都选yes同意，跟着claudecode指导去做即可。

### 成功页面：

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/45.png)

### 提示词：

### 启动OpenClaw

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/46.png)

按照第1课，用手机飞书打开相应机器人 发送消息，如遇到报错，发给clauecode让他改。

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/47.png)

### 提示词：

### 打开控制台界面

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/48.png)

现在你既可以从电脑上下达任务，也可以从飞书机器人随时指挥智能体干活。

（7）推荐给OpenClaw安装几个Skills：

### 操作网页技能：Agent-Browser

功能说明：它不只是搜索，而是能像真人一样打开网页、点击按钮、甚至截图。比如你想对比两家电商的价格，它能直接去两个网页帮你“逛”完。

### 在ClaudeCode中，输入

### 提示词：

### 给openclaw安装Agent-Browser技能

（好处是：如果遇到clawhub 速率限制的问题无法安装，ClaudeCode会自己换方式，从github等地方直接下载和配置）

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/49.png)

### 测试：飞书上或者在openclaw控制台发送

### 提示词：

### 帮我打开polymarket网站，截个图给我

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/50.jpg)

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/51.jpg)

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/52.jpg)

### 2、安装信息检索技能：Tavily Search

### 除了用ClaudeCode安装，也可以直接让龙虾安装技能

### 提示词：

### 安装Tavily Search技能

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/53.png)

去https://app.tavily.com/home 申请API Key（免费），发给openclaw。

### 安装Find Skills

### 提示词：安装find skills

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/54.png)

### 安装自进化技能：Self-Improving Agent

- 作用：从过去的错误和经验中学习，越用越聪明

### 提示词：

- 安装Self-Improving Agent
- （选择中文版）

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/55.png)

### 5、安装Skill Vetter

- 能在你安装任何新技能前自动扫描代码、拦截恶意逻辑并审查敏感权限，防止你的系统被植入病毒

### 提示词：安装Skill Vetter

### 实操案例1：批量数据处理与文档工程

### 提示词：

遍历 ~/Downloads/file 目录下的所有PDF文件，使用OCR技能提取其中的‘甲方名称’、‘合同金额’和‘合同编号’。将提取结果清洗后，保存为 ~/Downloads/file/summary.csv。如果遇到无法识别的文件，将其移动到 ~/Downloads/file/error 并记录原因。

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/56.png)

运行完毕后，openclaw自动写python脚本，识别合同，创建了csv统计表。

上百个文件的批量处理，都是类似的方法和提示词。

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/57.png)

进货单、出货单等文件的批量提取和表格运算处理，也可以用上面的方法。

### 实操案例2：股票跟踪、比特币全天盯盘和舆情分析

### 股票跟踪-提示词：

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

openclaw可能会问你Webhook 地址，你只需要发：我的飞书机器人ID是  ，Secret是： ，让他自己配置。

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/58.png)

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/59.png)

### 比特币全天盯盘和舆情分析：

### 提示词：

每10分钟检查一次 BTC/USDT 的价格，如果波动超过2%，或者资金费率异常，立即向我发送警报并总结原因。

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/60.png)

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/61.jpg)

### 实操案例3: 小红书消费趋势分析、竞品分析

例如：你是一个饮料行业公司，想分析小红书上的【饮料消费趋势】，并专门为【脉动产品】制定竞品分析策略

## 【提示词】

任务目标：分析 2026 年 Q1 小红书饮料消费趋势。

数据源：搜索关键词 #饮料推荐 #夏日饮品 #功能性饮料 #0糖饮料 #电解质水，采集近 30 天点赞 > 500 的热门笔记 200 篇。

分析维度：

成分趋势：统计高频出现的成分词（如：维生素B族、牛磺酸、椰子水、HMOs、益生菌、天然代糖）。

场景趋势：用户主要在什么场景喝？（例：健身后、加班提神、佐餐解辣、户外露营、酒后恢复）。

包装审美：分析高赞笔记封面的视觉特征（极简风、多巴胺配色、国潮插画、透明瓶身展示液色）。

痛点挖掘：用户在抱怨现有饮料什么？（太甜、粘嘴、没气、喝完不解渴、包装难开）。

输出要求：

生成一份《2026 饮料赛道机会点报告》。

列出 Top 5 上升最快的细分品类。

识别出 3 个尚未被巨头完全垄断的“微创新”方向。

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/62.png)

## 【提示词】

任务：对脉动及其主要竞品进行小红书深度舆情与产品力分析。

对比对象：

- 我方：脉动 [关注系列：脉动回来、脉动+、新品维生素饮料]
- 竞对 A：外星人电解质水
- 竞对 B：宝矿力水特
- 竞对 C：if/ Coco 等纯椰子水[[品牌]]

分析步骤：

- 声量与热度对比：统计各品牌在近 30 天的笔记数量、总互动量（赞藏评）。
- 计算“爆文率”（点赞>1000 的笔记占比）。
- 用户画像与场景差异：谁在喝外星人？（例：健身党、成分党、年轻女性）
- 谁在喝脉动？（例：学生、大众通勤、游戏玩家、轻度运动者）
- 关键发现：找出竞品占据但脉动缺失的场景（例如：外星人是否占据了“术后恢复”或“高强度燃脂”心智？脉动是否还停留在“口渴了”的基础心智？）
- 口碑与槽点分析 (NLP 情感分析)：提取用户对各品牌的负面评价关键词。假设发现：用户吐槽外星人“太淡像喝水”，吐槽宝矿力“太甜/有药味”，吐槽脉动“口味老旧/不够酷”。
- 提取正面评价关键词。假设发现：用户夸椰子水“天然健康”，夸脉动“便宜大碗/解渴快”。
- 营销玩法拆解：竞品最近在和哪些 KOL/KOC 合作？（电竞圈？瑜伽圈？美妆圈？）
- 竞品发起了什么挑战赛或话题？（例：#外星人补水挑战 vs #脉动状态回归）
- 视觉与包装审计：让 OpenClaw 描述竞品高赞笔记的封面图风格。脉动的蓝色瓶身在信息流中是否依然显眼？还是显得过时？

输出交付物：

- SWOT 分析表：针对脉动的优势、劣势、机会、威胁。
- 差距分析报告：脉动 vs 外星人/宝矿力 的核心差距在哪里？（是成分认知？还是品牌酷度？）
- 行动建议清单：基于数据，给出 3 条具体的产品改进建议和 3 条营销内容建议。

## 六、实操案例4: 分析基于OpenClaw的创业公司营收情况

数据源：https://trustmrr.com/special-category/openclaw

这个页面是 TrustMRR 平台上的一个专题分类页，专门展示基于 OpenClaw 生态系统构建的初创公司及其营收数据。

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/63.png)

## 【提示词】

#任务：

- 请根据提供的数据，撰写一份《OpenClaw 生态系统商业分析报告》。
- 数据源：https://trustmrr.com/special-category/openclaw

##要求：

报告需包含以下四个部分：

1、[[商业模式]]全景图

请将列出的公司按盈利模式进行分类统计，并计算各类别的总营收占比。

2、头部玩家深度拆解

选取营收最高的前 5 家公司，详细分析

3、市场趋势与机会洞察

4、给开发者的行动建议

如果我是一个想进入 OpenClaw 生态的开发者或创业者，基于这份数据，你会给我哪些建议？

##输出格式：

1个Markdown文档、1个pdf文档、1个HTML页面，要求美观。

生成的：Tina-OpenClaw 生态系统商业分析报告请见pdf

### Tina-OpenClaw 生态系统商业分析报告.pdf

最后还可以把网页部署到vercel云上。

### 注意：

- OpenClaw不是一个开箱即用的项目，是个试验性项目。对结果不满意的地方，要不断提出改进意见，让龙虾去修改。
- 养龙虾需要不断调教、不断帮他安装新技能、在做任务中总结经验、不断学习。
- 如果把OpenClaw的网页Dashboard关掉了，可以在终端输入指令，重新开启：
- openclaw dashboard

```
openclaw dashboard
```

- OpenClaw 🦞 本质是什么？

### 通过 IM 指挥 claude code

- 怎么实现的？

- agent sdk + skills + 定时任务 + IM连接器 + 记忆

当 Agent 跑偏、胡言乱语或死循环时，不要直接判死刑，

而是根据情况选 /stop、/restart、/new 三种修复动作：

/new 是“换脑子”，清空对话上下文重新开始；

/restart 是“换身体”，恢复系统但保留原会话脉络。

## 七、如何彻底卸载OpenClaw

### MAC打开终端（win在CMD窗口），启动 Claude

### 输入提示词：

### 彻底删除openclaw

### 补充：3月22日微信官方推出了龙虾插件，龙虾也可以接入微信了

## 【龙虾接入微信方法】

将 OpenClaw 接入微信，需要通过微信官方推出的 ClawBot 插件来实现。连接后，你就可以在微信聊天中直接向 OpenClaw（也被用户昵称为“龙虾”）发送指令并接收回复。

📱 第一步：在微信中启用插件

请将你的微信更新至最新版本。

打开微信，依次进入 我 → 设置 → 插件。

在插件列表中找到 微信ClawBot，点击进入 看到如下包含命令得页面就是已经启用该插件了。

![5-2 OpenClaw本地部署：打造你的AI数字员工 配图](/kb-media/qianshao5/5-2/64.png)

💻 第二步：在电脑上安装连接插件

在你部署了 OpenClaw 的电脑（Windows 或 Mac）上，打开命令行终端（Windows 上是 PowerShell 或 CMD，Mac 上是“终端”）。

复制并执行以下命令：

npx -y @tencent-weixin/openclaw-weixin-cli@latest install

```
npx -y @tencent-weixin/openclaw-weixin-cli@latest install
```

命令执行后，终端会显示一个二维码。

🔗 第三步：扫码绑定，完成连接

使用手机微信扫描电脑终端上显示的二维码。

在手机上确认授权，同意连接。

授权成功后，你的微信聊天列表里就会出现一个名为 ClawBot 的对话，就像“文件传输助手”一样。至此，连接就完成了！

### ⚠️ 重要提醒

在安装前请务必注意，不要安装 3.22 及以上版本的 OpenClaw，因为新版龙虾与微信 ClawBot 插件不兼容。

---

## 反向链接

> 以下页面正向链接到本页（双向链接的另一半）。

- **AI小课**：[[5-19 如何用Codex开发AI拍照姿势助手]], [[5-20 如何用Codex剪视频／写公文／做PPT]], [[5-19 如何用Codex开发AI拍照姿势应用]], [[5-20 如何用Codex自动剪视频、做PPT]]