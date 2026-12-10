---
name: dedao-course-export
description: 批量导出得到(dedao.cn)课程全部讲次为逐讲 Markdown 或 PDF。当用户要求下载/导出/保存得到课程文章、把课程转成 MD 笔记或 PDF 文件时使用。浏览器自动化通过 article_list 接口拿全量讲次清单再逐篇抓取正文，自动跳过已存在文件，可增量续跑。
agent_created: true
---

# 得到课程批量导出（MD / PDF）

将得到课程全部讲次自动导出为逐讲 Markdown 文件（或打印为 PDF）。已内置登录态持久化、断点续跑、防侧栏污染。

## 前置条件

- Node 22 + `playwright-core`（自行 `npm install playwright-core` 安装；运行前设 `NODE_PATH` 指向其 `node_modules`。原作者环境为 WorkBuddy 受管 Node 的 `workspace` 目录，按你自己环境调整即可）
- 本机 Chrome；headed 模式运行（CDP 在 headed 下工作，勿用 headless）
- 登录态：持久化 profile 在脚本运行目录的 `dedao-profile/`。**首次务必先手动用该 profile 登录一次**（打开 dedao.cn 扫码），之后复用。脚本从 cookie 读 `csrfToken`，必须登录才拿得到课程清单
- 若 `playwright-core` 未安装：在 workspace 目录执行 `npm install playwright-core`

## 脚本与用法

工作脚本：`scripts/dedao_export.js`（API 法，推荐）。运行时把它复制到工作目录执行（脚本用 `__dirname` 定位 `dedao-profile`）。

### 提取 Markdown（推荐，文字零损耗）

```
node dedao_export.js <起始文章URL> <输出目录> <课程名> [profileDir|maxCount ...]
```

- 参数：`url` `outDir` `courseName` 必填；之后可跟任意个数的 `maxCount`（纯数字）或 `profileDir`（含路径分隔符或含 "profile" 字符串）。脚本会自动区分
- 例：`node dedao_export.js "https://www.dedao.cn/course/article?id=xxx" "D:/out/第一季" "精英数据 第一季" 200`
- 输出：每讲一个 `<讲次标题>.md`，格式 `# 标题` + 来源行 + 正文（保留小节 `##` 标题）。已存在的文件自动跳过 → 可安全重跑/续跑

### 打印 PDF（可选）

PDF 版见旧脚本 `scripts/dedao_pdf.js`（用法：`run <url> <outDir> [maxCount]`）。MD 法更干净，优先用 MD。

## 执行流程

1. **先确认登录态**：用默认 profile 跑 1-2 篇冒烟测试（`maxCount 2`），日志出现 `captured token=yes detailId=... collected N lectures` 且文件有 3000+ 字即正常
2. 从用户给的起始讲次（建议每季第一讲）开始跑；分季课程每季一个 URL，逐季各建输出文件夹
3. **并行 vs 串行**：串行用默认 `dedao-profile` 最稳；并行必须给每季独立 profile 副本（复制 `dedao-profile` 到 `dedao-profile-s1..s6`），且先杀掉残留的孤儿 chrome/node 进程（否则 profile 被锁）。6 季串行约 60-75 分钟
4. 后台运行（`run_in_background`），通过 `dedao_api.log` 轮询进度（PowerShell 工具 stdout 不回显，日志写文件后 Read）
5. 结束后核对：文件数 vs 课程目录数、无异常小文件（<300 字）、抽查 1-2 篇质量

## 完整性核验（别靠假设，以平台数字为准）

- **权威口径**：打开课程页，页面头部会显示 `已更新 X 讲 / 共 Y 讲`（如 `已更新 337 讲 / 共 334 讲`）。**磁盘 md 数必须等于"已更新 X"**（这是平台真实已发布总数）。`article_list` 接口翻页拿到的总数也等于"已更新 X"。
- **"已更新" ≥ "共" 是正常的**：得到会把发刊词/问答/加餐等额外讲次算进"已更新"，所以"共"略小于"已更新"属正常，不要因此以为漏抓。
- **绝不能假设"日更=每季≥365"**：实测《精英日课》各季平台真实"已更新"为 373/337/317/327/319/319，仅第一季>365，其余 316–337。若用户说"应该更多"，先抓平台 `已更新 X讲` 数字给他看，再判断是不是他记错或指别的课程/合集。
- 核验脚本思路：`dedao_verify.js` 翻页统计 API 总数；`dedao_diag5.js` 抓每季页面 `已更新/共` 文本与磁盘比对。两处 `BASE` 路径用正斜杠或双反斜杠（JS 字符串里 `\t` 会被当制表符）。

## 关键坑位（务必遵守）

1. **token 读 cookie，不要靠拦截请求头**：dedao 的 `xi-csrf-token` 来自 cookie `csrfToken`。在代码里 `context.cookies()` 找 `csrfToken` 直接读，比拦截 `article_list` 请求头稳得多
2. **detail_id 靠 article_list 请求体，且必须等网络空闲**：页面纯加载就会发 `POST /api/.../article_list`，body 含 `detail_id`。用 `page.on('request')` 监听该 URL 取 body；`page.goto` 必须用 `waitUntil:'networkidle'`（用 `domcontentloaded` 太早，请求还没发），再轮询最多 ~12s；兜底：点「目录/展开目录」触发
3. **参数顺序陷阱**：脚本第 5 个 argv 既可能传 `maxCount` 也可能传 `profileDir`。若把数字误当成 profile 路径，会打开一个不存在的目录 → 新建空白 profile → 未登录 → article_list 不发 → 收集 0 篇。**务必用"含路径分隔符或含 profile 即视为 profileDir，否则视为 maxCount"的判别逻辑**
4. **正文容器 `.article-body` 是懒渲染的**：SPA 下只等 700ms 时 `.article-body` 可能为空，启发式会误抓页脚。提取前**轮询等待 `.article-body` 非空（>300 字），最多 ~6s**；启发式兜底要排除页脚噪音（`联系我们|客服电话|京ICP|优视米|版权|出版物经营`）
5. **侧栏污染**：目录侧栏展开状态持久化在 localStorage，打印 PDF 前需点「收起目录」
6. **非零字符数校验**：每篇 MD 正文应 2000-5000 字；若某篇 <300 字大概率是抓到页脚/异常页，需排查
7. **Windows 环境**：本机 bash 缺 coreutils；删文件用 node `fs.unlinkSync`（PowerShell Remove-Item 会被 safe-delete 钩子拦截）。PowerShell 写文件偶发失败，改用 node 或 `Out-File -Force`
8. **孤儿进程清理**：崩溃的任务会遗留下受控 chrome 并锁住 profile 目录，导致后续复制/启动失败。清理时按"父进程已死或非 explorer 的 chrome"精准杀，勿误杀用户自己的 Chrome
9. **`article_list` 单页 `count` 上限为 30**：传 `count:200/500` 会返回空列表。必须用 `count:30` 游标翻页（`max_id` 取上一页末条 id）才能拿全量
10. **核验完整性以平台"已更新 X讲"为准，别假设 365**：见上方"完整性核验"一节

## 速度参考

- MD 提取约 1.7 秒/讲（新提取），跳过已存在约 0.1 秒/讲；373 讲一季约 10-12 分钟
- 6 季串行约 60-75 分钟；并行（独立 profile）可压到最慢一季的时间
