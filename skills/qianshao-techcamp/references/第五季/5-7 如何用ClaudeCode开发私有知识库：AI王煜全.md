# 项目：Tina-巴菲特知识库

> 来源：前哨科技特训营（王煜全）· AI 小课要点 + 逐字稿提取。

## 本目录相邻

- 上一篇：[[5-6 如何用ClaudeCode开发AI知识库应用：巴菲特知识库]]
- 下一篇：[[5-8 如何用AI为工作降本增效：自动做海报、分镜图、PPT、播客、旅游攻略等]]

## 全文


> 系列：前哨AI小课 · 第五季（共 26 讲）
> 讲次：5-7 · 直播日期：2026-04-19
> 来源：前哨科技特训营 · AI小课（讲师 & 制作人 Tina，创新地图 VP）
> 索引：[[前哨AI小课第五季]]
> 整理：由《2026.8.30-【前哨AI小课】第五季要点总结.docx》转换，图文均来自原稿

---

## 【主要内容】

- 场景落地：企业内训与知识管理变革

营销/产品/咨询知识库等，专家经验的沉淀与复用

### 准备数据：汇总企业内私有数据

### 用AI做数据清洗、处理不同格式数据

## 三、实操案例：用ClaudeCode开发AI王煜全

- 创建基于LLM-wiki 模式的知识库
- 用ClaudeCode开发：王煜全知识库 & AI王煜全

## 四、实操案例：部署到云服务器、设置域名

## 【直播/回放地址】

https://apps2x1w9ld7667.h5.xet.citv.cn/v4/course/alive/l_69ddc2cce4b0694c5baee981?app_id=apps2X1w9ld7667&alive_mode=0&pro_id=p_69a525f9e4b0694c5b905323&type=2

## 【课前准备】

- 科学上网
- 学完第三节课、第六节课

![5-7 如何用ClaudeCode开发私有知识库：AI王煜全 配图](/kb-media/qianshao5/5-7/01.png)

![5-7 如何用ClaudeCode开发私有知识库：AI王煜全 配图](/kb-media/qianshao5/5-7/02.png)

![5-7 如何用ClaudeCode开发私有知识库：AI王煜全 配图](/kb-media/qianshao5/5-7/03.png)

![5-7 如何用ClaudeCode开发私有知识库：AI王煜全 配图](/kb-media/qianshao5/5-7/04.png)

## 一、场景落地：企业内训与知识管理变革

还在为企业内部文档杂乱无章、知识难以传承而烦恼吗？是否渴望拥有一个7x24小时在线、精通企业所有业务细节的“AI专家”，用于员工培训和日常答疑？

![5-7 如何用ClaudeCode开发私有知识库：AI王煜全 配图](/kb-media/qianshao5/5-7/05.png)

这不是一个简单的问答机器人，而是一个拥有结构化思维、能主动整理和关联知识的企业级AI大脑！

- 营销知识库：整合市场分析报告、竞品动态、成功案例、话术库，赋能销售团队快速响应客户疑问，生成个性化方案。
- 产品知识库：结构化产品文档、技术规格、迭代日志、FAQ，让产品、研发、客服团队对产品信息了如指掌。
- 技术支持知识库：沉淀故障排查手册、解决方案、最佳实践，提升技术支持效率，降低重复性问题处理成本。
- 员工培训与入职：新员工可快速通过AI专家了解公司文化、业务流程、规章制度，加速融入。
- 内部专家系统：将资深员工的经验、项目复盘、决策逻辑转化为可查询、可复用的知识资产。

## 二、准备数据：汇总企业内私有数据

### 多格式数据处理：

文档类：PDF、Word、PPT、Excel、TXT等都转成Markdown格式。

代码类：项目源码、技术文档、API文档。

沟通类：会议纪要、重要邮件、IM聊天记录（需脱敏）。

多媒体类：视频（需转成文字）、演示文稿。

AI工具：ClaudeCode、MarkItDown

### 微软开源的 MarkItDown

项目地址： https://github.com/microsoft/markitdown

由微软开源的 MarkItDown 在 GitHub 上已获得超过 8 万星。

它专为将各种文件格式转换为对大模型友好的 Markdown 格式而设计。

格式支持全面：PDF、PPT、Excel、Word、图片（含OCR）、音频（含转录）、HTML、CSV、JSON 等。

### 用AI做数据清洗与预处理：

文本提取：从PDF、图片等非结构化数据中提取核心文本信息。

内容去重与标准化：识别并合并重复内容，统一术语和格式。

敏感信息过滤：自动识别并脱敏个人隐私、商业机密等敏感数据。

初步结构化：将零散信息进行初步归类。

### AI工具：ClaudeCode

## 三、实操案例：用ClaudeCode开发AI王煜全

- 1、Andrej Kaparthy的LLM Wiki模式原理：
- 地址：https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
- 一种使用 LLM 构建个人知识库的模式。
- （1）传统 RAG（检索增强生成）： 就像你每次去图书馆查书。你问AI一个问题，AI就去你的文件堆里翻找，看完就忘。下次问同样的复杂问题，它又要重新翻一遍。
- （2）LLM Wiki（Karpathy 推荐）： 就像你雇佣了一个终身图书管理员。你每给它一本新书，它不只是读，而是把书里的精华写进一本巨大的、永久的百科全书（Wiki）里。这本百科全书里的词条是互相链接的。

### 核心原理总结：

- 不是让AI“临时查资料”，而是让AI“永久编译知识”。Wiki是核心资产，LLM是维护Wiki的AI员工。

### LLM-Wiki模式，具体如何用到开发里？

- 你可以把这个系统看作一个“基于文件系统的知识编译器”。

### 系统架构（目录结构）

| 层级 | 目录名 | 作用 | 谁来负责 |
| --- | --- | --- | --- |
| 原始资料层 | raw/ | 存放你下载的所有PDF、网页、图片、数据。只读，永不修改。 | 你（用户） |
| 知识库层 | wiki/ | 存放AI生成的Markdown文件。包含实体、概念、摘要。这是核心产出。 | LLM（AI） |
| 配置层 | schema/ 或 config.md | 存放指令（Prompt），告诉AI怎么写Wiki、有什么规则。 | 你和LLM共同维护 |

### 数据流向：

- raw/（原始资料：股东信、访谈原文）
- ↓  LLM 摄取（ingest.py）
- wiki/（Obsidian 知识库：结构化摘要 + 双向链接）
- ↓  构建脚本（build）
- code/web/public/data/（JSON 索引 + 图谱数据）
- ↓
- 前端网站（Vue 展示：浏览、搜索、知识图谱、AI 问答）
- 简单说：raw/ 是原料，wiki/ 是用 Obsidian 格式组织的知识库，code/web/ 是面向用户的网站，网站的数据来源于 wiki 的 Markdown 文件。

### 实操案例：从零开发王煜全知识库 和 AI王煜全

说明：AI 王煜全所有内容仅用于科技产业分析与研究，不构成任何投资建议。

- （要开发企业私人知识库，把数据换成你自己企业数据和专家经验即可）

![5-7 如何用ClaudeCode开发私有知识库：AI王煜全 配图](/kb-media/qianshao5/5-7/06.png)

![5-7 如何用ClaudeCode开发私有知识库：AI王煜全 配图](/kb-media/qianshao5/5-7/07.png)

![5-7 如何用ClaudeCode开发私有知识库：AI王煜全 配图](/kb-media/qianshao5/5-7/08.png)

![5-7 如何用ClaudeCode开发私有知识库：AI王煜全 配图](/kb-media/qianshao5/5-7/09.png)

![5-7 如何用ClaudeCode开发私有知识库：AI王煜全 配图](/kb-media/qianshao5/5-7/10.png)

![5-7 如何用ClaudeCode开发私有知识库：AI王煜全 配图](/kb-media/qianshao5/5-7/11.png)

![5-7 如何用ClaudeCode开发私有知识库：AI王煜全 配图](/kb-media/qianshao5/5-7/12.png)

![5-7 如何用ClaudeCode开发私有知识库：AI王煜全 配图](/kb-media/qianshao5/5-7/13.png)

![5-7 如何用ClaudeCode开发私有知识库：AI王煜全 配图](/kb-media/qianshao5/5-7/14.png)

![5-7 如何用ClaudeCode开发私有知识库：AI王煜全 配图](/kb-media/qianshao5/5-7/15.png)

（1）准备数据：

建立项目文件夹：aiwang，在此文件夹下建立raw文件夹存放数据，

把王煜全讲课文字稿pdf、要闻评论txt、对外演讲doc文档，都放在raw下面的相应文件夹里。

（稍后claudecode会去处理不同格式数据，变成md文件，cc会自动放在相应文件夹里）

### 如下图：

![5-7 如何用ClaudeCode开发私有知识库：AI王煜全 配图](/kb-media/qianshao5/5-7/16.png)

（2）项目开发

### 架构图：

![5-7 如何用ClaudeCode开发私有知识库：AI王煜全 配图](/kb-media/qianshao5/5-7/17.png)

![5-7 如何用ClaudeCode开发私有知识库：AI王煜全 配图](/kb-media/qianshao5/5-7/18.png)

### 提示词

- 开启plan模式，请在【aiwang3】文件夹里，开发一个【Tina-王煜全知识库】带有【AI王煜全】问答功能。具体实现技术架构和细节，请参照文件夹里的 【AI巴菲特提示词.md】文档
- 知识库原始数据在：【raw】文件夹，你需要按照提示词文档要求，开启subagent并行处理，把知识库所有数据处理成md文档。
- AI巴菲特提示词.md文档如下：
- 开发一个Tina-巴菲特知识库，项目需求如下# 项目：Tina-巴菲特知识库## 项目概述基于 Andrej Karpathy 的 LLM Wiki 模式（https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f），构建一个巴菲特投资思想知识图谱网站。核心理念：不做每次从零检索的传统 RAG，而是让 LLM **预编译知识**成结构化 Wiki，查询时直接使用已编译好的知识回答。包含三大模块：1. **知识库**（Markdown Wiki）— 结构化的巴菲特信件、访谈、概念、公司、人物页面，使用 双向链接，兼容 Obsidian 图谱视图2. **前端网站**（Vue 3）— 深邃蓝金配色，浏览知识库、D3.js 知识图谱可视化、全文搜索3. **AI 巴菲特**（Express + Anthropic API）— 基于知识库的巴菲特风格智能对话，SSE 流式输出，需密码验证## 工作流- **Claude Code** = 程序员：写代码、生成/维护 Markdown 页面、用 subagent 并行摄取大量文件- **Obsidian** = 查看器：打开 wiki/ 文件夹，利用关系图谱查看知识网络全貌---## 原始数据巴菲特资料来源（已准备好的 Markdown 文件）：- `巴菲特信汇总/` — 219 个知识节点（98篇信件 + 49概念 + 61公司 + 7人物），已结构化为 Markdown- `巴菲特访谈/` — 25+ 篇演讲与访谈记录注意：巴菲特访谈中如有段永平等非巴菲特内容，请从 SUMMARY.md 中删除相关条目。---## 第一步：知识库基础设施### 目录结构```buffet1/├── PROMPT.md              # 本文件├── ARCHITECTURE.md        # 架构图文档├── raw/                   # 原始资料（只读不改）│   ├── letters/│   │   ├── partnership/   # 合伙人信 (1956-1970) 35篇│   │   ├── berkshire/     # 伯克希尔股东信 (1965-2024) 60篇│   │   └── special/       # 特别信件 3篇│   ├── interviews/        # 访谈和演讲 26篇│   ├── concepts/          # 投资概念 49个│   ├── companies/         # 公司 61家│   ├── people/            # 人物 7位│   └── data/              # 索引数据├── wiki/                  # LLM 生成和维护的知识页面│   ├── SCHEMA.md          # Wiki 结构规则│   ├── README.md          # 知识库入口页面│   ├── index.md           # 全页面目录（自动生成）│   ├── log.md             # 操作日志│   ├── concepts/          # 49个概念页│   ├── companies/         # 61个公司页│   ├── people/            # 7个人物页│   ├── interviews/        # 26个访谈摘要页（AI 生成）│   ├── letters/           # 98个信件摘要页（AI 生成）│   └── insights/          # 交叉分析（后续生成）├── docs/                  # 文档└── code/                  # 脚本和前端    ├── convert_existing.py  # 批量转换已有内容到 wiki 格式    ├── fix_headings.py      # 修复缺失的 Markdown 标题标记（第一轮）    ├── fix_headings2.py     # 基于已知标题列表精确匹配（第二轮）    ├── fix_paragraphs.py    # 修复长段落缺失换行    ├── update_index.py      # 重新生成 index.md    ├── ingest.py            # Anthropic API 批量摄取脚本    └── web/                 # Vue 3 前端 + Express 后端```### SCHEMA.md 核心规则1. 所有页面必须用 Markdown 格式2. 必须包含 YAML frontmatter：```yaml---title: "页面标题"type: letter-summary | interview-summary | concept | company | person | insight | indexdate: YYYY-MM-DDsource: "原始文件路径"tags: [标签1, 标签2]related: []created: YYYY-MM-DDupdated: YYYY-MM-DD---```3. 必须使用 `双向链接` 关联实体4. 每个实体必须有独立页面5. 6 种页面类型：letter-summary, interview-summary, concept, company, person, insight6. 摘要页结构：`# 标题` → `## 核心要点` → `## 详细摘要` → `## 提到的概念` → `## 提到的公司` → `## 提到的人物` → `## 原文金句`---### Python 脚本说明#### convert_existing.py批量转换 raw/ 中已有的概念/公司/人物页面到 wiki 格式（不调 API）：- 去掉所有 `> **Source**`、`> **Type**` 行和所有 `---` 分隔线（遍历每行删除，不要用 skip_zone 模式）- 添加 YAML frontmatter- 扫描正文中的已知实体名，替换为 `实体名` 双向链接  - 按名称长度降序匹配  - 避免自链接  - 跳过标题行和代码块  - **重要**：输入文本不含 YAML frontmatter，insert_wikilinks 函数**不需要跟踪 frontmatter 状态**，否则文中的 `---` 会被误判为 frontmatter 开始- 支持 --dry-run 和 --category 参数#### fix_headings.py + fix_headings2.py原始数据中子标题丢失了 `##` 标记，两轮修复：- 第一轮：检测独立短行（<=25字、前一行为空、非正文特征）自动加 `##`- 第二轮：基于已知标题列表精确匹配（`概念解析`、`定义与起源`、`核心要义`、`实践应用`、`公司简介`、`投资故事`、`巴菲特评价精选`、`人物简介` 等），在标题前后加空行#### fix_paragraphs.py修复超长行（>150字符）在中文句号后分段，加空行分隔。#### ingest.pyAnthropic API 批量摄取脚本：- 读取 raw/ 中的原文- 调用 Claude API 生成结构化摘要（20-30% 原文长度）- 自动插入 双向链接- 保存到 wiki/ 对应目录- 更新 log.md- 支持 --all / --dry-run / 单文件 / 单目录模式#### update_index.py扫描 wiki/ 所有页面，重新生成 index.md（按分类组织的表格目录）。#### build-data.py（code/web/scripts/）扫描 wiki/ 生成前端所需的 JSON 数据文件：- `public/data/wiki-index.json` — 所有页面的 title/type/date/path/category/summary/links/tags- `public/data/graph.json` — 从 双向链接 提取节点(nodes)和边(edges)- `public/data/search-index.json` — 搜索用- `public/data/pages/*.md` — 复制 wiki markdown 供前端读取- `public/data/raw/` — 复制 raw/letters/ 和 raw/interviews/ 原文### 摄取访谈和股东信用 Claude Code 的 subagent 并行处理：- **26 篇访谈**：每个 agent 处理 1 篇，写入 wiki/interviews/- **98 篇股东信**：每个 agent 处理 5 篇（分批），写入 wiki/letters/- 每篇摘要约为原文 20-30%最终目标：wiki/ 中应有 **241 个知识页面**，知识图谱约 **570 节点、4000+ 条边**。---## 第二步：前端网站 + AI 巴菲特### 技术栈```json{  "dependencies": {    "vue": "^3.5.0",    "vue-router": "^4.5.0",    "d3": "^7.9.0",    "markdown-it": "^14.1.0",    "express": "^4.21.0",    "cors": "^2.8.5",    "@anthropic-ai/sdk": "^0.39.0"  },  "devDependencies": {    "@vitejs/plugin-vue": "^5.2.0",    "vite": "^6.0.0"  }}```- `"type": "module"` — 全项目 ESM- Vite 配置 proxy `/api` → `http://localhost:3001`### 前端文件结构```code/web/├── package.json├── vite.config.js├── .env                  # ANTHROPIC_API_KEY 和 ANTHROPIC_BASE_URL（gitignore）├── .gitignore            # .env, node_modules/, dist/├── index.html            # 标题: Tina-巴菲特知识库, favicon: 🎩├── server.js             # Express 后端 API├── scripts/│   └── build-data.py     # 生成前端 JSON 数据├── public/│   └── data/             # build-data.py 生成的静态数据│       ├── wiki-index.json│       ├── graph.json│       ├── search-index.json│       ├── pages/        # wiki markdown 页面副本│       └── raw/          # 原文副本（信件+访谈）└── src/    ├── main.js    ├── App.vue           # 深色侧边栏 + 内容区布局    ├── router.js         # 5 条路由    ├── style.css         # 深邃蓝金设计系统（全局样式）    └── views/        ├── Home.vue          # 首页（Hero+图谱+统计+搜索+TOP15+时间线）        ├── PageView.vue      # Markdown 页面详情 + 原文全文折叠        ├── CategoryView.vue  # 分类列表页        ├── GraphView.vue     # D3.js 力导向知识图谱        └── ChatView.vue      # AI 巴菲特对话（密码验证+SSE流式）```### 路由| 路由 | 组件 | 说明 ||------|------|------|| `/` | Home.vue | 首页仪表盘 || `/page/:category/:slug` | PageView.vue | 知识页面详情 || `/category/:type` | CategoryView.vue | 分类列表 || `/graph` | GraphView.vue | 知识图谱 || `/chat` | ChatView.vue | AI 巴菲特 |---### 侧边栏布局（App.vue）侧边栏宽度 250px，深蓝黑背景（#191D2B），字号 15px，fixed 定位。```📚 Tina-巴菲特知识库          ← 白色 logo，16px，font-weight: 700─────────────────────🏠 知识库首页  索引                          ← nav-label: 11px, 大写, #6C7293  💡 核心概念          49       ← 数量用灰色圆角胶囊  🏢 投资公司          61  👤 关键人物           7  来源  🎤 访谈与演讲        26  ✉️ 股东信            98  工具  🕸️ 知识图谱─────────────────────🧑‍💼 AI 巴菲特    NEW            ← 固定底部，金色渐变背景+蓝色NEW徽章```---### 首页（Home.vue）1. **Hero 区**（深蓝渐变 #191D2B → #252D45）：   - 左侧：标题（24px白色 font-weight:700）+ 副标题（13px灰色）+ 两个按钮     - 「🧑‍💼 问 AI 巴菲特」— 金色底（#C5961B）深色字，圆角 22px     - 「🕸️ 探索知识图谱」— 半透明白底 + 白色边框   - 右侧：**迷你知识图谱动画**（D3.js 力导向图，240×150px，透明背景，亮色节点，半透明白色连线，4秒后停止模拟）2. **统计卡片**（4列白底卡片，顶部 3px 彩色装饰条）：   - 每张：emoji 图标 + 数字**并排一行**（图标在左，数字在右），下方标签   - 四种颜色条：砖红(信件)/蓝(概念)/绿(公司)/紫(访谈)   - hover 上浮 2px + 阴影   - 点击跳转到对应分类3. **搜索框**：左侧 🔍 图标，灰底无边框，聚焦蓝色描边，搜索 wiki-index.json4. **核心投资概念 TOP 15**（色块区域样式）：   - **米黄色背景区块**（#F7F3EC），圆角 16px，内边距 28px   - 标题「核心投资概念」金色（#8B6914）font-weight:700 22px，右侧灰色「TOP 15」   - 内容：**白底圆角胶囊 chip**（白底 + 浅灰边框 #E0DCD5 + 圆角 22px）   - 每个 chip：`名称`(14px font-weight:500) + **金色圆形数字徽章**（#B8922A 底白字，圆角 11px，高 22px）   - 横向流式排列（flex-wrap: wrap，gap 10px），自动换行   - hover 上浮 1px + 阴影   - 数据来源：根据 graph.json 的 edges 统计每个概念被引用次数，取 TOP 155. **重要公司 TOP 15**：   - **浅绿色背景区块**（#F0F4EF）   - 标题绿色（#3D7A52），右侧「TOP 15」   - chip 内数字徽章为**绿色**（#47956A）   - 其余同概念6. **关键人物**（card 卡片内）：   - 网格布局（repeat(auto-fill, minmax(120px, 1fr))）   - 每张：首字母彩色圆形头像（48px）+ 名字（14px bold）+ 引用次数（11px gray）   - hover 上浮 3px + 蓝色淡背景7. **时间线**（card 卡片内）：   - 1956-2025 圆点分布图（相对定位）   - 蓝=合伙人信、绿=伯克希尔股东信、紫=访谈、橙=特别信件   - hover 放大 2x   - 底部图例8. **快速导航**（card 卡片内）：6 个按钮网格，hover 蓝色边框上浮---### 详情页（PageView.vue）- **面包屑**：首页 / 分类名 / 当前页标题- **页面头部**：深蓝渐变背景 + 分类彩色胶囊标签（badge-概念蓝/公司绿/人物金/访谈紫/信件砖红）+ 白色大标题 28px + 灰色日期- **正文**：白色卡片容器（padding 32px），h2 有底部分割线，行高 1.8，双向链接 可点击跳转- **原文全文**（仅信件和访谈，且 wiki 页面 frontmatter 有 source 字段时显示）：  - 从 frontmatter 的 `source` 字段推断 raw 原文路径（如 `raw/interviews/xxx.md` → `/data/raw/interviews/xxx.md`）  - 折叠区块：`▶ 📄 原文全文 — 展开阅读完整原文`  - 点击展开/收起，最大高度 80vh 可滚动  - 原文中的 `> **Source**` 和 `> **Type**` 行在渲染时过滤掉### 分类列表页（CategoryView.vue）- 面包屑 + 分类标题（h1）- 搜索框（按标题和摘要过滤）- 白色卡片列表，每行：标题 + 日期（右侧灰色），hover 蓝色淡背景 + 右移 4px- 数据来源：wiki-index.json 按 category 过滤### 知识图谱（GraphView.vue）- Hero 区显示节点/连接数- 图例：蓝=概念、绿=公司、金=人物、紫=访谈- D3.js 力导向图（全宽，高 calc(100vh - 200px)），白色卡片容器- 支持缩放（zoom 0.2-5x）、拖拽节点- 点击节点跳转到对应详情页- 节点大小：unknown 3px，其他 6px- 节点描边：白色 1.5px- 连线：#E5E5EA 0.5px- 标签：9px 灰色，仅非 unknown 节点显示### AI 对话页（ChatView.vue）- **密码验证**：进入前先显示居中白色卡片  - 🔐 图标 + 「访问密码」标题  - 密码输入框（居中对齐，letter-spacing 2px）  - 密码：通过环境变量 `ACCESS_PASSWORD` 配置（后端验证，前端不含明文）  - 错误时显示砖红色提示  - 「确认进入」蓝色按钮- **对话界面**：  - Hero 区：「AI 巴菲特」标题  - 空态：🎩 图标 + 提示语 + 示例问题  - 用户消息：蓝色底(--accent)白字气泡，右对齐，圆角 18px（右下 6px）  - AI 消息：浅灰底(--bg-secondary)，左对齐，圆角 18px（左下 6px）  - 头像：用户 👤，AI 🎩，32px 圆形  - 输入区：圆角输入框 22px + 蓝色「发送」按钮  - **SSE 流式输出**：边生成边显示，先显示「思考中...」占位  - Markdown 渲染（markdown-it）---## 设计系统：「深邃蓝金」配色```css:root {  /* 页面底色 */  body background: #E8E6E1;  /* 内容区 */  --bg-primary: #FAFAFA;  --bg-secondary: #F2F2F4;  --bg-tertiary: #FFFFFF;  /* 侧边栏 — 深蓝黑 */  --sidebar-bg: #191D2B;  --sidebar-border: #272C3E;  --sidebar-text: #D1D5E4;  --sidebar-text-secondary: #6C7293;  --sidebar-hover: #21263A;  --sidebar-active-bg: rgba(86, 141, 229, 0.14);  --sidebar-active: #568DE5;  /* 文字 */  --text-primary: #1A1A1A;  --text-secondary: #6B6B6B;  --text-tertiary: #9B9B9B;  /* 强调色 — 蓝金双色 */  --accent: #3B7DD8;  --accent-hover: #2B62AD;  --accent-light: rgba(59, 125, 216, 0.07);  --gold: #C5961B;  --gold-light: rgba(197, 150, 27, 0.08);  /* 语义色 */  --color-concept: #3B7DD8;   /* 蓝 */  --color-company: #47956A;   /* 绿 */  --color-person: #C5961B;    /* 金 */  --color-interview: #7E5FAD; /* 紫 */  --color-letter: #C2604A;    /* 砖红 */  /* 边框/阴影/圆角 */  --border: #DCDCDC;  --border-light: #EAEAEA;  --shadow-sm/md/lg;  --radius-sm: 8px;  --radius-md: 12px;  --radius-lg: 16px;  --radius-pill: 20px;  --sidebar-width: 250px;}```**关键设计规则：**1. 三层层次：页面底色 #E8E6E1 → 内容区 #FAFAFA → 卡片 #FFFFFF2. 所有 Hero/页面头部用深蓝渐变（#191D2B → #1E2438 → #252D45），白色文字3. 概念区块米黄(#F7F3EC) + 公司区块浅绿(#F0F4EF) + 白底 chip + 圆形数字徽章4. 迷你图谱**透明背景**，节点亮色，连线半透明白色5. AI 巴菲特底部按钮金色渐变 + NEW 蓝色徽章6. 字体统一：-apple-system, BlinkMacSystemFont, "SF Pro Text", "PingFang SC", "Hiragino Sans GB", sans-serif7. 所有标题 font-weight: 700，letter-spacing: -0.02em8. 所有交互 transition: all 0.2s ease9. 侧边栏细滚动条（4px）---## 后端（Express server.js）### API 端点`POST /api/chat` — SSE 流式输出### 检索算法（两阶段智能检索）**启动时预加载**：- `wiki-index.json`（241 页的 title/summary/links/category）- `graph.json`（567 节点、4072 边）- 内存构建：邻接表(neighbors) + title 索引(indexByTitle)**阶段 1 — 中文友好多粒度匹配**：- 对问题文本生成 2-4 字滑动窗口 ngrams（解决中文分词问题）- 保留空格分割的完整词（处理英文）- 评分规则：  - 标题完全包含在问题中 → +50  - 问题包含在标题中 → +40  - ngram 命中标题 → +8  - ngram 命中摘要 → +3  - links 关联词命中问题 → +6- 取 TOP 4 直接命中**阶段 2 — 图谱关联扩展**：- 遍历直接命中页面在 graph 中的邻居- 邻居自身也必须跟问题有一定相关性（score > 0）- 补充最多 2 个关联页面- 最终返回 4-6 个高度相关页面**上下文构建**：- 读取命中页面的完整 wiki markdown（`public/data/pages/` 下的预编译页面）- 每页取前 3000 字（wiki 页面本身就是精炼摘要，无需暴力截取）### 环境变量```ANTHROPIC_API_KEY=your-keyANTHROPIC_BASE_URL=https://api.aicodewith.com   # 可选，API 中转站ANTHROPIC_MODEL=claude-sonnet-4-6                # 可选，默认值```### SSE 响应格式```data: {"text":"生成的文本片段"}data: {"text":"下一个片段"}...data: {"done":true,"sources":["页面1","页面2"]}```### 启动方式```bashcd buffet1/code/webpython scripts/build-data.py              # 从 wiki/ 生成前端数据npm installnode --env-file=.env server.js            # 后端 :3001（Node v22+ 原生支持 --env-file）npx vite --host                           # 前端 :5173（proxy /api → :3001）```---## 技术约束- JavaScript ES6+，package.json 中 `"type": "module"`- Vue 3 Composition API（`<script setup>`）- 不用 gray-matter 解析 frontmatter，直接字符串 split `---`- D3.js 图谱支持缩放、拖拽、点击节点跳转- convert_existing.py 中 insert_wikilinks **不跟踪 frontmatter 状态**- strip_existing_header 去掉所有 `> **Source**`、`> **Type**` 行和所有 `---`（遍历每行删除）- 转换完成后需要运行 fix_headings.py、fix_headings2.py、fix_paragraphs.py 修复格式- Node v22+ 使用 `--env-file=.env` 加载环境变量，不需要 dotenv- 后端使用 Anthropic SDK 的 `.messages.stream()` 做 SSE 流式输出- 前端使用 `fetch` + `ReadableStream` 读取 SSE，用 Vue 响应式数组替换（`messages.value[idx] = {...}`）触发视图更新## 参考资料- Karpathy LLM Wiki 模式：https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f- 参考前端 chip 样式：https://buffett-letters-eir.pages.dev/- 配色方案：深邃蓝金（深色侧边栏 + 灰色底色 + 白色内容区 + 金色/蓝色强调）

```
开发一个Tina-巴菲特知识库，项目需求如下

# 项目：Tina-巴菲特知识库

## 项目概述
基于 Andrej Karpathy 的 LLM Wiki 模式（https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f），构建一个巴菲特投资思想知识图谱网站。
核心理念：不做每次从零检索的传统 RAG，而是让 LLM **预编译知识**成结构化 Wiki，查询时直接使用已编译好的知识回答。
包含三大模块：
1. **知识库**（Markdown Wiki）— 结构化的巴菲特信件、访谈、概念、公司、人物页面，使用 双向链接，兼容 Obsidian 图谱视图
2. **前端网站**（Vue 3）— 深邃蓝金配色，浏览知识库、D3.js 知识图谱可视化、全文搜索
3. **AI 巴菲特**（Express + Anthropic API）— 基于知识库的巴菲特风格智能对话，SSE 流式输出，需密码验证

## 工作流
- **Claude Code** = 程序员：写代码、生成/维护 Markdown 页面、用 subagent 并行摄取大量文件
- **Obsidian** = 查看器：打开 wiki/ 文件夹，利用关系图谱查看知识网络全貌

---

## 原始数据
巴菲特资料来源（已准备好的 Markdown 文件）：
- `巴菲特信汇总/` — 219 个知识节点（98篇信件 + 49概念 + 61公司 + 7人物），已结构化为 Markdown
- `巴菲特访谈/` — 25+ 篇演讲与访谈记录

注意：巴菲特访谈中如有段永平等非巴菲特内容，请从 SUMMARY.md 中删除相关条目。
---

## 第一步：知识库基础设施

### 目录结构
```
buffet1/
├── PROMPT.md              # 本文件
├── ARCHITECTURE.md        # 架构图文档
├── raw/                   # 原始资料（只读不改）
│   ├── letters/
│   │   ├── partnership/   # 合伙人信 (1956-1970) 35篇
│   │   ├── berkshire/     # 伯克希尔股东信 (1965-2024) 60篇
│   │   └── special/       # 特别信件 3篇
│   ├── interviews/        # 访谈和演讲 26篇
│   ├── concepts/          # 投资概念 49个
│   ├── companies/         # 公司 61家
│   ├── people/            # 人物 7位
│   └── data/              # 索引数据
├── wiki/                  # LLM 生成和维护的知识页面
│   ├── SCHEMA.md          # Wiki 结构规则
│   ├── README.md          # 知识库入口页面
│   ├── index.md           # 全页面目录（自动生成）
│   ├── log.md             # 操作日志
│   ├── concepts/          # 49个概念页
│   ├── companies/         # 61个公司页
│   ├── people/            # 7个人物页
│   ├── interviews/        # 26个访谈摘要页（AI 生成）
│   ├── letters/           # 98个信件摘要页（AI 生成）
│   └── insights/          # 交叉分析（后续生成）
├── docs/                  # 文档
└── code/                  # 脚本和前端
├── convert_existing.py  # 批量转换已有内容到 wiki 格式
├── fix_headings.py      # 修复缺失的 Markdown 标题标记（第一轮）
├── fix_headings2.py     # 基于已知标题列表精确匹配（第二轮）
├── fix_paragraphs.py    # 修复长段落缺失换行
├── update_index.py      # 重新生成 index.md
├── ingest.py            # Anthropic API 批量摄取脚本
└── web/                 # Vue 3 前端 + Express 后端
```

### SCHEMA.md 核心规则
1. 所有页面必须用 Markdown 格式
2. 必须包含 YAML frontmatter：
```yaml
---
title: "页面标题"
type: letter-summary | interview-summary | concept | company | person | insight | index
date: YYYY-MM-DD
source: "原始文件路径"
tags: [标签1, 标签2]
related: []
created: YYYY-MM-DD
updated: YYYY-MM-DD
---
```
3. 必须使用 `双向链接` 关联实体
4. 每个实体必须有独立页面
5. 6 种页面类型：letter-summary, interview-summary, concept, company, person, insight
6. 摘要页结构：`# 标题` → `## 核心要点` → `## 详细摘要` → `## 提到的概念` → `## 提到的公司` → `## 提到的人物` → `## 原文金句`
---

### Python 脚本说明

#### convert_existing.py
批量转换 raw/ 中已有的概念/公司/人物页面到 wiki 格式（不调 API）：
- 去掉所有 `> **Source**`、`> **Type**` 行和所有 `---` 分隔线（遍历每行删除，不要用 skip_zone 模式）
- 添加 YAML frontmatter
- 扫描正文中的已知实体名，替换为 `实体名` 双向链接
- 按名称长度降序匹配
- 避免自链接
- 跳过标题行和代码块
- **重要**：输入文本不含 YAML frontmatter，insert_wikilinks 函数**不需要跟踪 frontmatter 状态**，否则文中的 `---` 会被误判为 frontmatter 开始
- 支持 --dry-run 和 --category 参数

#### fix_headings.py + fix_headings2.py
原始数据中子标题丢失了 `##` 标记，两轮修复：
- 第一轮：检测独立短行（<=25字、前一行为空、非正文特征）自动加 `##`
- 第二轮：基于已知标题列表精确匹配（`概念解析`、`定义与起源`、`核心要义`、`实践应用`、`公司简介`、`投资故事`、`巴菲特评价精选`、`人物简介` 等），在标题前后加空行

#### fix_paragraphs.py
修复超长行（>150字符）在中文句号后分段，加空行分隔。

#### ingest.py
Anthropic API 批量摄取脚本：
- 读取 raw/ 中的原文
- 调用 Claude API 生成结构化摘要（20-30% 原文长度）
- 自动插入 双向链接
- 保存到 wiki/ 对应目录
- 更新 log.md
- 支持 --all / --dry-run / 单文件 / 单目录模式

#### update_index.py
扫描 wiki/ 所有页面，重新生成 index.md（按分类组织的表格目录）。

#### build-data.py（code/web/scripts/）
扫描 wiki/ 生成前端所需的 JSON 数据文件：
- `public/data/wiki-index.json` — 所有页面的 title/type/date/path/category/summary/links/tags
- `public/data/graph.json` — 从 双向链接 提取节点(nodes)和边(edges)
- `public/data/search-index.json` — 搜索用
- `public/data/pages/*.md` — 复制 wiki markdown 供前端读取
- `public/data/raw/` — 复制 raw/letters/ 和 raw/interviews/ 原文

### 摄取访谈和股东信
用 Claude Code 的 subagent 并行处理：
- **26 篇访谈**：每个 agent 处理 1 篇，写入 wiki/interviews/
- **98 篇股东信**：每个 agent 处理 5 篇（分批），写入 wiki/letters/
- 每篇摘要约为原文 20-30%

最终目标：wiki/ 中应有 **241 个知识页面**，知识图谱约 **570 节点、4000+ 条边**。
---

## 第二步：前端网站 + AI 巴菲特

### 技术栈
```json
{
"dependencies": {
"vue": "^3.5.0",
"vue-router": "^4.5.0",
"d3": "^7.9.0",
"markdown-it": "^14.1.0",
"express": "^4.21.0",
"cors": "^2.8.5",
"@anthropic-ai/sdk": "^0.39.0"
},
"devDependencies": {
"@vitejs/plugin-vue": "^5.2.0",
"vite": "^6.0.0"
}
}
```
- `"type": "module"` — 全项目 ESM
- Vite 配置 proxy `/api` → `http://localhost:3001`

### 前端文件结构
```
code/web/
├── package.json
├── vite.config.js
├── .env                  # ANTHROPIC_API_KEY 和 ANTHROPIC_BASE_URL（gitignore）
├── .gitignore            # .env, node_modules/, dist/
├── index.html            # 标题: Tina-巴菲特知识库, favicon: 🎩
├── server.js             # Express 后端 API
├── scripts/
│   └── build-data.py     # 生成前端 JSON 数据
├── public/
│   └── data/             # build-data.py 生成的静态数据
│       ├── wiki-index.json
│       ├── graph.json
│       ├── search-index.json
│       ├── pages/        # wiki markdown 页面副本
│       └── raw/          # 原文副本（信件+访谈）
└── src/
├── main.js
├── App.vue           # 深色侧边栏 + 内容区布局
├── router.js         # 5 条路由
├── style.css         # 深邃蓝金设计系统（全局样式）
└── views/
├── Home.vue          # 首页（Hero+图谱+统计+搜索+TOP15+时间线）
├── PageView.vue      # Markdown 页面详情 + 原文全文折叠
├── CategoryView.vue  # 分类列表页
├── GraphView.vue     # D3.js 力导向知识图谱
└── ChatView.vue      # AI 巴菲特对话（密码验证+SSE流式）
```

### 路由
| 路由 | 组件 | 说明 |
|------|------|------|
| `/` | Home.vue | 首页仪表盘 |
| `/page/:category/:slug` | PageView.vue | 知识页面详情 |
| `/category/:type` | CategoryView.vue | 分类列表 |
| `/graph` | GraphView.vue | 知识图谱 |
| `/chat` | ChatView.vue | AI 巴菲特 |
---

### 侧边栏布局（App.vue）
侧边栏宽度 250px，深蓝黑背景（#191D2B），字号 15px，fixed 定位。
```
📚 Tina-巴菲特知识库          ← 白色 logo，16px，font-weight: 700
─────────────────────
🏠 知识库首页
索引                          ← nav-label: 11px, 大写, #6C7293
💡 核心概念          49       ← 数量用灰色圆角胶囊
🏢 投资公司          61
👤 关键人物           7
来源
🎤 访谈与演讲        26
✉️ 股东信            98
工具
🕸️ 知识图谱
─────────────────────
🧑‍💼 AI 巴菲特    NEW            ← 固定底部，金色渐变背景+蓝色NEW徽章
```
---

### 首页（Home.vue）
1. **Hero 区**（深蓝渐变 #191D2B → #252D45）：
- 左侧：标题（24px白色 font-weight:700）+ 副标题（13px灰色）+ 两个按钮
- 「🧑‍💼 问 AI 巴菲特」— 金色底（#C5961B）深色字，圆角 22px
- 「🕸️ 探索知识图谱」— 半透明白底 + 白色边框
- 右侧：**迷你知识图谱动画**（D3.js 力导向图，240×150px，透明背景，亮色节点，半透明白色连线，4秒后停止模拟）

2. **统计卡片**（4列白底卡片，顶部 3px 彩色装饰条）：
- 每张：emoji 图标 + 数字**并排一行**（图标在左，数字在右），下方标签
- 四种颜色条：砖红(信件)/蓝(概念)/绿(公司)/紫(访谈)
- hover 上浮 2px + 阴影
- 点击跳转到对应分类

3. **搜索框**：左侧 🔍 图标，灰底无边框，聚焦蓝色描边，搜索 wiki-index.json
4. **核心投资概念 TOP 15**（色块区域样式）：
- **米黄色背景区块**（#F7F3EC），圆角 16px，内边距 28px
- 标题「核心投资概念」金色（#8B6914）font-weight:700 22px，右侧灰色「TOP 15」
- 内容：**白底圆角胶囊 chip**（白底 + 浅灰边框 #E0DCD5 + 圆角 22px）
- 每个 chip：`名称`(14px font-weight:500) + **金色圆形数字徽章**（#B8922A 底白字，圆角 11px，高 22px）
- 横向流式排列（flex-wrap: wrap，gap 10px），自动换行
- hover 上浮 1px + 阴影
- 数据来源：根据 graph.json 的 edges 统计每个概念被引用次数，取 TOP 15

5. **重要公司 TOP 15**：
- **浅绿色背景区块**（#F0F4EF）
- 标题绿色（#3D7A52），右侧「TOP 15」
- chip 内数字徽章为**绿色**（#47956A）
- 其余同概念

6. **关键人物**（card 卡片内）：
- 网格布局（repeat(auto-fill, minmax(120px, 1fr))）
- 每张：首字母彩色圆形头像（48px）+ 名字（14px bold）+ 引用次数（11px gray）
- hover 上浮 3px + 蓝色淡背景

7. **时间线**（card 卡片内）：
- 1956-2025 圆点分布图（相对定位）
- 蓝=合伙人信、绿=伯克希尔股东信、紫=访谈、橙=特别信件
- hover 放大 2x
- 底部图例

8. **快速导航**（card 卡片内）：6 个按钮网格，hover 蓝色边框上浮
---

### 详情页（PageView.vue）
- **面包屑**：首页 / 分类名 / 当前页标题
- **页面头部**：深蓝渐变背景 + 分类彩色胶囊标签（badge-概念蓝/公司绿/人物金/访谈紫/信件砖红）+ 白色大标题 28px + 灰色日期
- **正文**：白色卡片容器（padding 32px），h2 有底部分割线，行高 1.8，双向链接 可点击跳转
- **原文全文**（仅信件和访谈，且 wiki 页面 frontmatter 有 source 字段时显示）：
- 从 frontmatter 的 `source` 字段推断 raw 原文路径（如 `raw/interviews/xxx.md` → `/data/raw/interviews/xxx.md`）
- 折叠区块：`▶ 📄 原文全文 — 展开阅读完整原文`
- 点击展开/收起，最大高度 80vh 可滚动
- 原文中的 `> **Source**` 和 `> **Type**` 行在渲染时过滤掉

### 分类列表页（CategoryView.vue）
- 面包屑 + 分类标题（h1）
- 搜索框（按标题和摘要过滤）
- 白色卡片列表，每行：标题 + 日期（右侧灰色），hover 蓝色淡背景 + 右移 4px
- 数据来源：wiki-index.json 按 category 过滤

### 知识图谱（GraphView.vue）
- Hero 区显示节点/连接数
- 图例：蓝=概念、绿=公司、金=人物、紫=访谈
- D3.js 力导向图（全宽，高 calc(100vh - 200px)），白色卡片容器
- 支持缩放（zoom 0.2-5x）、拖拽节点
- 点击节点跳转到对应详情页
- 节点大小：unknown 3px，其他 6px
- 节点描边：白色 1.5px
- 连线：#E5E5EA 0.5px
- 标签：9px 灰色，仅非 unknown 节点显示

### AI 对话页（ChatView.vue）
- **密码验证**：进入前先显示居中白色卡片
- 🔐 图标 + 「访问密码」标题
- 密码输入框（居中对齐，letter-spacing 2px）
- 密码：通过环境变量 `ACCESS_PASSWORD` 配置（后端验证，前端不含明文）
- 错误时显示砖红色提示
- 「确认进入」蓝色按钮
- **对话界面**：
- Hero 区：「AI 巴菲特」标题
- 空态：🎩 图标 + 提示语 + 示例问题
- 用户消息：蓝色底(--accent)白字气泡，右对齐，圆角 18px（右下 6px）
- AI 消息：浅灰底(--bg-secondary)，左对齐，圆角 18px（左下 6px）
- 头像：用户 👤，AI 🎩，32px 圆形
- 输入区：圆角输入框 22px + 蓝色「发送」按钮
- **SSE 流式输出**：边生成边显示，先显示「思考中...」占位
- Markdown 渲染（markdown-it）

---

## 设计系统：「深邃蓝金」配色
```css
:root {
/* 页面底色 */
body background: #E8E6E1;
/* 内容区 */
--bg-primary: #FAFAFA;
--bg-secondary: #F2F2F4;
--bg-tertiary: #FFFFFF;
/* 侧边栏 — 深蓝黑 */
--sidebar-bg: #191D2B;
--sidebar-border: #272C3E;
--sidebar-text: #D1D5E4;
--sidebar-text-secondary: #6C7293;
--sidebar-hover: #21263A;
--sidebar-active-bg: rgba(86, 141, 229, 0.14);
--sidebar-active: #568DE5;
/* 文字 */
--text-primary: #1A1A1A;
--text-secondary: #6B6B6B;
--text-tertiary: #9B9B9B;
/* 强调色 — 蓝金双色 */
--accent: #3B7DD8;
--accent-hover: #2B62AD;
--accent-light: rgba(59, 125, 216, 0.07);
--gold: #C5961B;
--gold-light: rgba(197, 150, 27, 0.08);
/* 语义色 */
--color-concept: #3B7DD8;   /* 蓝 */
--color-company: #47956A;   /* 绿 */
--color-person: #C5961B;    /* 金 */
--color-interview: #7E5FAD; /* 紫 */
--color-letter: #C2604A;    /* 砖红 */
/* 边框/阴影/圆角 */
--border: #DCDCDC;
--border-light: #EAEAEA;
--shadow-sm/md/lg;
--radius-sm: 8px;
--radius-md: 12px;
--radius-lg: 16px;
--radius-pill: 20px;
--sidebar-width: 250px;
}
```
**关键设计规则：**
1. 三层层次：页面底色 #E8E6E1 → 内容区 #FAFAFA → 卡片 #FFFFFF
2. 所有 Hero/页面头部用深蓝渐变（#191D2B → #1E2438 → #252D45），白色文字
3. 概念区块米黄(#F7F3EC) + 公司区块浅绿(#F0F4EF) + 白底 chip + 圆形数字徽章
4. 迷你图谱**透明背景**，节点亮色，连线半透明白色
5. AI 巴菲特底部按钮金色渐变 + NEW 蓝色徽章
6. 字体统一：-apple-system, BlinkMacSystemFont, "SF Pro Text", "PingFang SC", "Hiragino Sans GB", sans-serif
7. 所有标题 font-weight: 700，letter-spacing: -0.02em
8. 所有交互 transition: all 0.2s ease
9. 侧边栏细滚动条（4px）
---

## 后端（Express server.js）

### API 端点
`POST /api/chat` — SSE 流式输出

### 检索算法（两阶段智能检索）
**启动时预加载**：
- `wiki-index.json`（241 页的 title/summary/links/category）
- `graph.json`（567 节点、4072 边）
- 内存构建：邻接表(neighbors) + title 索引(indexByTitle)

**阶段 1 — 中文友好多粒度匹配**：
- 对问题文本生成 2-4 字滑动窗口 ngrams（解决中文分词问题）
- 保留空格分割的完整词（处理英文）
- 评分规则：
- 标题完全包含在问题中 → +50
- 问题包含在标题中 → +40
- ngram 命中标题 → +8
- ngram 命中摘要 → +3
- links 关联词命中问题 → +6
- 取 TOP 4 直接命中

**阶段 2 — 图谱关联扩展**：
- 遍历直接命中页面在 graph 中的邻居
- 邻居自身也必须跟问题有一定相关性（score > 0）
- 补充最多 2 个关联页面
- 最终返回 4-6 个高度相关页面

**上下文构建**：
- 读取命中页面的完整 wiki markdown（`public/data/pages/` 下的预编译页面）
- 每页取前 3000 字（wiki 页面本身就是精炼摘要，无需暴力截取）

### 环境变量
```
ANTHROPIC_API_KEY=your-key
ANTHROPIC_BASE_URL=https://api.aicodewith.com   # 可选，API 中转站
ANTHROPIC_MODEL=claude-sonnet-4-6                # 可选，默认值
```

### SSE 响应格式
```
data: {"text":"生成的文本片段"}
data: {"text":"下一个片段"}
...
data: {"done":true,"sources":["页面1","页面2"]}
```

### 启动方式
```bash
cd buffet1/code/web
python scripts/build-data.py              # 从 wiki/ 生成前端数据
npm install
node --env-file=.env server.js            # 后端 :3001（Node v22+ 原生支持 --env-file）
npx vite --host                           # 前端 :5173（proxy /api → :3001）
```
---

## 技术约束
- JavaScript ES6+，package.json 中 `"type": "module"`
- Vue 3 Composition API（`<script setup>`）
- 不用 gray-matter 解析 frontmatter，直接字符串 split `---`
- D3.js 图谱支持缩放、拖拽、点击节点跳转
- convert_existing.py 中 insert_wikilinks **不跟踪 frontmatter 状态**
- strip_existing_header 去掉所有 `> **Source**`、`> **Type**` 行和所有 `---`（遍历每行删除）
- 转换完成后需要运行 fix_headings.py、fix_headings2.py、fix_paragraphs.py 修复格式
- Node v22+ 使用 `--env-file=.env` 加载环境变量，不需要 dotenv
- 后端使用 Anthropic SDK 的 `.messages.stream()` 做 SSE 流式输出
- 前端使用 `fetch` + `ReadableStream` 读取 SSE，用 Vue 响应式数组替换（`messages.value[idx] = {...}`）触发视图更新

## 参考资料
- Karpathy LLM Wiki 模式：https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
- 参考前端 chip 样式：https://buffett-letters-eir.pages.dev/
- 配色方案：深邃蓝金（深色侧边栏 + 灰色底色 + 白色内容区 + 金色/蓝色强调）

```

- 让ClaudeCode开发完 知识库后，如何让大模型自动更新和维护？

### 第一步：投喂新数据（Ingest）

- 你把新的王煜全讲课文字稿、采访、演讲等文本放进 raw文件夹。

### 第二步：触发编译（Compile）

- 在Claude Code 对话框中输入

### 提示词：

- 请读取 raw/ 中所有新增文件，根据规则更新 wiki/ 目录。提取关键观点，更新相关公司和产业分析的数据，并建立新的双向链接。

### 第三步：健康检查（Lint）

- 这一步很重要！ 随着资料变多，知识库可能会变“脏”。
- 需要定期（比如每周）告诉 Claude Code做健康检查维护知识库：

### 提示词：

- 请运行 Lint 检查。扫描 wiki/ 目录，找出没有反向链接的孤立页面，检查是否有过时的或者相互冲突的数据，并生成一份体检报告。

### 知识库新增数据维护 例如：

最开始我只做了2025年1月1日-2026年3月30日的科技特训营所有文字稿，后来增加了2024年的半年数据。

![5-7 如何用ClaudeCode开发私有知识库：AI王煜全 配图](/kb-media/qianshao5/5-7/19.png)

![5-7 如何用ClaudeCode开发私有知识库：AI王煜全 配图](/kb-media/qianshao5/5-7/20.png)

![5-7 如何用ClaudeCode开发私有知识库：AI王煜全 配图](/kb-media/qianshao5/5-7/21.png)

![5-7 如何用ClaudeCode开发私有知识库：AI王煜全 配图](/kb-media/qianshao5/5-7/22.png)

![5-7 如何用ClaudeCode开发私有知识库：AI王煜全 配图](/kb-media/qianshao5/5-7/23.png)

### 如何给【AI王煜全】 配置AI大模型：

- 发给claudecode 你的中转站apikey，让它给后端配上claude大模型
- （因为开发已经完成，AI专家问答的后端也可以接国内AI模型，例如Qwen、minimax、GLM等）

### 提示词：

### 我的claude模型 API如下：

- ANTHROPIC_API_KEY=sk-acxxxxxx（换成你的api key）
- ANTHROPIC_BASE_URL=https://api.aicodewith.com
- 模型选择：claude-sonnet-4-6
- 注：如果测试出bug，直接发给claudecode 让它解决。
- 注：在开发过程中，如果claudecode无法读取github内容，用下面提示词：

### 提示词：

- 我有clash软件端口7890，你可以访问外网。
- 如果你的科学上网软件不行，cc还是无法访问github，那么在claudecode里输入

### 提示词：

### 安装Github Cli

### 本地测试通过后，如何部署到云服务器上？

- Vercel无法部署本项目后端，所以选用fly.io平台。
- 注册登录网站：https://fly.io/

### 提示词：

- 把这个项目部署到fly.io上，服务器选美国。
- 然后按照AI提示去操作。

![5-7 如何用ClaudeCode开发私有知识库：AI王煜全 配图](/kb-media/qianshao5/5-7/24.png)

![5-7 如何用ClaudeCode开发私有知识库：AI王煜全 配图](/kb-media/qianshao5/5-7/25.png)

### 部署完成：

![5-7 如何用ClaudeCode开发私有知识库：AI王煜全 配图](/kb-media/qianshao5/5-7/26.png)

- 注：要让 Claude Code 在写代码或执行命令时不再每次都需要你输入 yes 批准，你可以使用官方提供的 “跳过权限确认” 模式。（小白不建议给这个权限，有一定风险）。
- 在启动 Claude Code 时，加上这个参数即可自动批准所有操作（包括文件写入、命令执行等）：

claude --dangerously-skip-permissions

```
claude --dangerously-skip-permissions
```

- ⚠️ 注意：该模式会完全信任 AI 的所有操作，请确保只在可信项目或受控环境中使用，避免意外修改或删除重要文件。

### 补充内容：

Claude Code 专用的代码库深度安全审计 Prompt，值得收藏！

Conduct a thorough security audit of this codebase.

Check for:

1. Exposed API keys, secrets, or credentials hardcoded anywhere

2. SQL injection vulnerabilities

3. Authentication and authorization flaws

4. Insecure direct object references

5. Missing input validation or sanitization

6. Sensitive data exposure in logs or error messages

7. Insecure dependencies or outdated packages

8. CORS misconfigurations

9. XSS vulnerabilities

10. Any critical security issues that could lead to data breaches

For each issue found, explain: what it is, where it is, why it's dangerous, and how to fix it. Prioritize by severity.

跑完之后 Claude 会逐条给你列出问题、说明风险等级、给出修复方法。

几个值得注意的地方：

- API密钥泄露是最常见的安全隐患。在AI编程时，AI往往会直接将密钥硬编码到代码中，或是写入会被提交至版本控制系统的配置文件里，而许多开发者对此毫无察觉。
- 认证逻辑是最容易出错的环节。当提出“帮我加一个登录功能”这类需求时，AI生成的实现方案未必能满足实际的安全要求，必须单独进行审查。
- 安全检测并非一劳永逸。每次添加新功能后都应重新运行检测，而不是仅在发布前跑一次来应付了事。

---

## 反向链接

> 以下页面正向链接到本页（双向链接的另一半）。

- **AI小课**：[[5-6 如何用ClaudeCode开发AI知识库应用：巴菲特知识库]], [[5-8 如何用AI为工作降本增效：自动做海报、分镜图、PPT、播客、旅游攻略等]], [[5-4 如何用AI制作漫剧和短剧]], [[5-8 如何用AI为工作降本增效：自动做海报、分镜图、PPT、播客、旅游攻略等]]