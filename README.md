# Skill Pack · 知识库技能合集

八个 WorkBuddy Skill，全部资料随包内置。除「得到课程导出」需联网登录外，其余均为离线知识库（不联网、不调用 API）。

| # | Skill | 内容 | 规模 |
|---|---|---|---|
| 1 | `jingying-rike` | 万维钢《精英日课》六季全集讲稿底本（得到课程文稿），含总目录 + 季索引 | 1992 讲 / 29 MB |
| 2 | `modern-thinking-tools` | 万维钢《现代思维工具100讲》：100 个思维工具 + 19 篇问答原文 | 约 70 万字 / 1.3 MB |
| 3 | `qianshao-techcamp` | 王煜全「前哨科技特训营」第 1-7 季（2020-2026）全量直播文稿与课件 | 46 MB |
| 4 | `pdd-course-kb` | 拼多多课程精校文稿：权重、流量、直通车/投产比、店群、活动矩阵、定价、测款等 | 500 KB |
| 5 | `help-me-understand` | 帮我看懂论文/报告/复杂方案/难懂的 AI 回答，含文字、图示、交互 HTML 模板 | 40 KB |
| 6 | `pdd-three-courses` | 拼多多三派合参：纪主任（强付费）× 黄大人（流量）× 宗泽（数据诊断），含公式/决策表/红线/逐集文稿 | 83 集 / 5 MB |
| 7 | `dedao-course-export` | 得到（dedao.cn）课程批量导出为逐讲 Markdown / PDF，可断点续跑 | 20 KB |
| 8 | `liuqing-western-modern-thought` | 刘擎《西方现代思想》：41 讲主线 + 视频课/加餐/答疑/书单 | 73 篇 / 1.4 MB |

## 目录结构

```
skill-pack/
├── skills/
│   ├── jingying-rike/                    ← 精英日课六季
│   │   ├── SKILL.md
│   │   ├── references/精英数据/          ← 六季讲稿 + 总目录 + 季索引
│   │   └── 安装说明.txt
│   ├── modern-thinking-tools/            ← 现代思维工具100讲
│   │   ├── SKILL.md
│   │   ├── references/
│   │   └── scripts/
│   ├── qianshao-techcamp/                ← 前哨科技特训营 1-7 季
│   │   ├── SKILL.md
│   │   ├── references/
│   │   └── 安装说明.txt
│   ├── pdd-course-kb/                    ← 拼多多课程知识库
│   │   ├── SKILL.md
│   │   └── references/
│   ├── help-me-understand/               ← 帮我看懂
│   │   ├── SKILL.md
│   │   ├── references/
│   │   └── examples/
│   ├── pdd-three-courses/                ← 拼多多三派合参
│   │   ├── SKILL.md
│   │   ├── references/                   ← 公式 / 决策表 / 红线 / transcripts（83 集）
│   │   ├── scripts/
│   │   └── 安装说明.txt
│   ├── dedao-course-export/              ← 得到课程导出
│   │   ├── SKILL.md
│   │   └── scripts/
│   └── liuqing-western-modern-thought/   ← 西方现代思想
│       ├── SKILL.md
│       ├── references/                   ← concepts.md / map.md / corpus/
│       └── scripts/find.py
├── install.ps1                           ← Windows 一键安装
├── install.sh                            ← macOS / Linux 一键安装
└── README.md
```

## 安装

**Windows（PowerShell）**

```powershell
# 在解压后的 skill-pack 目录内执行
pwsh -File .\install.ps1
```

**macOS / Linux**

```bash
bash install.sh
```

脚本会把 `skills/` 下每个目录复制到用户级技能目录：

- Windows: `C:\Users\<你>\.workbuddy\skills\`
- macOS / Linux: `~/.workbuddy/skills/`

已存在同名目录时脚本会先备份为 `<name>.bak-<时间戳>`，不会静默覆盖。

手动安装也行：把 `skills/` 里的子目录整个拖进上面的技能目录即可。

## 使用

安装后**重启 WorkBuddy 会话**（或新建对话），在可用技能列表中即可看到这些 skill；直接提问即可自动触发，例如：

- 「按精英日课讲讲反脆弱这一讲」「凯利公式怎么用在决策上」
- 「前哨怎么看 AI Agent 这个方向」「韦伯的工具理性会带来什么问题」
- 「保本投产比怎么算」「帮我看懂这篇论文」

触发词与适用范围写在各自 `SKILL.md` 的 `description` 字段里，可自行查看。

## 依赖

- 离线知识库（前 6 项 + 第 8 项）：`modern-thinking-tools`、`pdd-three-courses`、`liuqing-western-modern-thought` 的 `scripts/find.py` 需要 Python 3（可选，仅用于语料内检索；不装也能靠阅读 `references/` 工作）。其余无外部依赖。
- `dedao-course-export`：需 Node.js 22 + `playwright-core`（`npm install playwright-core`）+ 本机 Chrome；首次使用需扫码登录得到账号以持久化登录态。详见该技能 `SKILL.md`。

## 说明

- 全部内容为课程文稿整理，仅供个人学习研究，请勿商用或二次分发。
- 各技能相互独立，可单独复制其中一个分享。
- 分享版已清除本机元数据与个人记忆文件，不含原作者隐私数据。
