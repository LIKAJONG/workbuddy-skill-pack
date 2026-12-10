# 5-11 如何用ClaudeCode部署多智能体AI投研系统

> 来源：前哨科技特训营（王煜全）· AI 小课要点 + 逐字稿提取。

## 本目录相邻

- 上一篇：[[5-10 如何用AI做游戏：ClaudeCode+ChatGPT从策划到开发]]
- 下一篇：[[5-12 如何用AI快速量产科普／财经／解说类视频]]

## 全文


> 系列：前哨AI小课 · 第五季（共 26 讲）
> 讲次：5-11 · 直播日期：2026-05-17
> 来源：前哨科技特训营 · AI小课（讲师 & 制作人 Tina，创新地图 VP）
> 索引：[[前哨AI小课第五季]]
> 整理：由《2026.8.30-【前哨AI小课】第五季要点总结.docx》转换，图文均来自原稿

---

## 【主要内容】

### TradingAgents多智能体金融分析架构介绍

### 实操案例：本地部署TradingAgent系统

- 实操案例：股票分析、智能体辩论、交易决策分析
- 配置修改、模型切换、数据源替换等技巧

## 【直播/回放地址】

https://apps2x1w9ld7667.h5.xiaoeknow.com/v4/course/alive/l_6a0424e1e4b0694c5bc1f81a?app_id=apps2X1w9ld7667&alive_mode=0&pro_id=p_69a525f9e4b0694c5b905323&type=2

## 【课前准备】

- 科学上网
- 登陆Github（用gmail登陆）
- https://github.com/
- 学完第三讲ClaudeCode

注意：所有内容仅用于学习AI前沿技术，不能作为投资建议。

### TradingAgents多智能体金融分析架构介绍

TradingAgents 项目地址：

https://github.com/TauricResearch/TradingAgents

### TradingAgents介绍：

是由 Tauric Research 开发的一个基于大语言模型（LLM）的多智能体金融交易框架，模拟现实世界对冲基金运作模式的复杂系统。github上超过74k星标。

### 🚀 项目核心定位

TradingAgents 的核心理念是将复杂的交易任务分解给不同的“AI 角色”，通过模拟真实交易室的协作流程（研究、辩论、交易、风控）来做出投资决策。它主要用于研究目的，而非直接的实盘交易工具。

### ✨ 核心亮点与架构

该项目最大的特色在于其多智能体协作机制和极高的灵活性。

### 1. 模拟真实的交易团队架构

系统内部署了多个具有特定专长的 LLM 智能体，它们各司其职：

- 分析师团队 (Analyst Team):

基本面分析师: 深入挖掘公司财报、财务指标。

- 情绪分析师 (Sentiment Analyst): 聚合新闻、Reddit 和 StockTwits 的情绪，判断市场热度。
- 新闻分析师: 监控全球宏观经济新闻。
- 技术分析师: 利用 MACD、RSI 等技术指标分析价格走势。
- 研究员团队 (Researcher Team):设有看涨 (Bullish) 和 看跌 (Bearish) 研究员，它们会对分析师的结论进行结构化辩论，平衡潜在收益与风险。
- 交易员 (Trader): 综合各方报告，决定交易时机和规模。
- 风控与组合经理 (Risk Management & Portfolio Manager): 评估整体风险，拥有最终交易批准权。

### 2. 强大的技术特性

- 广泛的模型支持 (2026年主流全覆盖):支持 OpenAI (GPT-5.x系列)、Google (Gemini 3.x)、Anthropic (Claude 4.x)、xAI (Grok 4.x)、DeepSeek。
- 国产模型支持: 特别支持阿里的 Qwen (通义千问)、智谱的 GLM 以及 MiniMax，并区分了国际版和中国区 endpoints。
- 本地模型: 支持 Ollama，允许用户在本地运行私有模型。
- 企业级: 支持 Azure OpenAI 和 AWS Bedrock。
- 状态持久化与恢复 (Persistence & Recovery):决策日志: 自动记录每次决策和反思，供后续分析。
- 断点续传 (Checkpoint Resume): 利用 LangGraph 的特性，如果进程中断，可以从中断处恢复，无需从头开始分析。
- 多语言与配置灵活性:支持多种语言界面。
- 可通过环境变量 (TRADINGAGENTS_*) 覆盖默认配置。

![5-11 如何用ClaudeCode部署多智能体AI投研系统 配图](/kb-media/qianshao5/5-11/01.png)

## 二、实操案例：本地部署TradingAgent系统

启动ClaudeCode，模型选择sonnet4.6即可

新建文件夹：TradingAgents

### 提示词：

帮我在TradingAgents2文件夹里部署这个项目：

https://github.com/TauricResearch/TradingAgents

![5-11 如何用ClaudeCode部署多智能体AI投研系统 配图](/kb-media/qianshao5/5-11/02.png)

![5-11 如何用ClaudeCode部署多智能体AI投研系统 配图](/kb-media/qianshao5/5-11/03.png)

如果采用claude模型 可以直接输入提示词：

帮我配成claude模型，就是claudecode使用的这个aicodewith的claude模型api

![5-11 如何用ClaudeCode部署多智能体AI投研系统 配图](/kb-media/qianshao5/5-11/04.png)

因为多智能体推理分析花费token较多，建议把TradingAgents设置模型为：deepseek ，输入提示词：

帮我配成deepseek模型 ，我的api是：xxxx ，模型选择为deepseek v4 pro。

https://platform.deepseek.com/usage

## 三、实操案例：股票分析、智能体辩论、交易决策分析

- 注意：所有内容仅用于学习AI前沿技术，不能作为投资建议。

### 按照课程直播/回放操作

### 第一步必须运行下面命令

- 让智能体可以用clash软件科学看世界。不然会报错yfinance访问频次受限等问题。

### 命令：

- $env:HTTP_PROXY="http://127.0.0.1:7890"$env:HTTPS_PROXY="http://127.0.0.1:7890"

```
$env:HTTP_PROXY="http://127.0.0.1:7890"
$env:HTTPS_PROXY="http://127.0.0.1:7890"
```

![5-11 如何用ClaudeCode部署多智能体AI投研系统 配图](/kb-media/qianshao5/5-11/05.png)

### 第二步：启动TradingAgents系统

### 命令：

### tradingagents

![5-11 如何用ClaudeCode部署多智能体AI投研系统 配图](/kb-media/qianshao5/5-11/06.png)

![5-11 如何用ClaudeCode部署多智能体AI投研系统 配图](/kb-media/qianshao5/5-11/07.png)

![5-11 如何用ClaudeCode部署多智能体AI投研系统 配图](/kb-media/qianshao5/5-11/08.png)

![5-11 如何用ClaudeCode部署多智能体AI投研系统 配图](/kb-media/qianshao5/5-11/09.png)

按下【空格】选择智能体

![5-11 如何用ClaudeCode部署多智能体AI投研系统 配图](/kb-media/qianshao5/5-11/10.png)

![5-11 如何用ClaudeCode部署多智能体AI投研系统 配图](/kb-media/qianshao5/5-11/11.png)

![5-11 如何用ClaudeCode部署多智能体AI投研系统 配图](/kb-media/qianshao5/5-11/12.png)

![5-11 如何用ClaudeCode部署多智能体AI投研系统 配图](/kb-media/qianshao5/5-11/13.png)

会让你粘贴api key。

去deepseek官网申请，预存5块钱就够用很久，

https://platform.deepseek.com/api_keys

![5-11 如何用ClaudeCode部署多智能体AI投研系统 配图](/kb-media/qianshao5/5-11/14.png)

![5-11 如何用ClaudeCode部署多智能体AI投研系统 配图](/kb-media/qianshao5/5-11/15.png)

![5-11 如何用ClaudeCode部署多智能体AI投研系统 配图](/kb-media/qianshao5/5-11/16.png)

![5-11 如何用ClaudeCode部署多智能体AI投研系统 配图](/kb-media/qianshao5/5-11/17.png)

![5-11 如何用ClaudeCode部署多智能体AI投研系统 配图](/kb-media/qianshao5/5-11/18.png)

![5-11 如何用ClaudeCode部署多智能体AI投研系统 配图](/kb-media/qianshao5/5-11/19.png)

### 多智能体 讨论后的投研分析报告：

![5-11 如何用ClaudeCode部署多智能体AI投研系统 配图](/kb-media/qianshao5/5-11/20.png)

![5-11 如何用ClaudeCode部署多智能体AI投研系统 配图](/kb-media/qianshao5/5-11/21.png)

![5-11 如何用ClaudeCode部署多智能体AI投研系统 配图](/kb-media/qianshao5/5-11/22.png)

![5-11 如何用ClaudeCode部署多智能体AI投研系统 配图](/kb-media/qianshao5/5-11/23.png)

![5-11 如何用ClaudeCode部署多智能体AI投研系统 配图](/kb-media/qianshao5/5-11/24.png)

注意：所有内容仅用于学习AI前沿技术，不能作为投资建议。

### 基于项目做二次开发：

基于这个项目做一个网站，要求手机和电脑都可以访问，用户输入股票代码，在页面就可以展示多智能体分析的过程和报告以及最终结果。

![5-11 如何用ClaudeCode部署多智能体AI投研系统 配图](/kb-media/qianshao5/5-11/25.png)

---

## 反向链接

> 以下页面正向链接到本页（双向链接的另一半）。

- **AI小课**：[[5-10 如何用AI做游戏：ClaudeCode+ChatGPT从策划到开发]], [[5-12 如何用AI快速量产科普／财经／解说类视频]], [[5-10 如何用AI做游戏：ClaudeCode+ChatGPT从策划到开发]], [[5-12 如何用AI快速量产科普财经解说类视频]]