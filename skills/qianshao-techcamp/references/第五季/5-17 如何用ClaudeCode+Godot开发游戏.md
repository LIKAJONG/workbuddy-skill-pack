# 一关汽车加减钱跑酷游戏开发需求文档## 项目目标开发一款 3D 汽车跑酷游戏。玩家驾驶普通车自动向前行驶，通过左右移动选择不同数学门，使当前金额增加、减少、乘倍或除倍。游戏只开发 1 个关卡。到达终点后：- 当前金额 >= 300：显示“升级为豪华跑车”结算页面。- 当前金额 < 300：显示“金额不足”结算页面。当前金额允许为负数。---## 核心玩法玩家只能左右移动。车辆自动前进。支持：- A / D- ← / →- 鼠标拖拽- 触摸拖拽车辆不能离开赛道边界。---## 金额系统每局开始：```textCurrentMoney = 0```金额显示位置：- HUD- 汽车上方金额允许为负数。例如：```text0 - 20 = -20-50 × 2 = -100-90 ÷ 3 = -30```---## 数学门支持四种门：| 类型 | 显示 | 计算 ||---|---|---|| 加钱 | +50 | CurrentMoney += 50 || 减钱 | -50 | CurrentMoney -= 50 || 乘法 | ×2 | CurrentMoney *= 2 || 除法 | ÷2 | CurrentMoney = floor(CurrentMoney / 2) |---## 双门机制每组门有左门和右门。玩家只能选择一个。同一组门只能触发一次。未选择的门不生效。---## 关卡配置道路长度：```text160m```目标金额：```text300```数学门配置：| 门组 | 左门 | 右门 ||---|---|---|| 1 | +20 | -20 || 2 | +50 | -50 || 3 | ×2 | +80 || 4 | -100 | +120 || 5 | ×3 | ÷2 || 6 | +150 | -150 || 7 | ×2 | -200 || 8 | +300 | ÷3 |障碍物：```text10 个```每次碰撞：```textCurrentMoney -= 20```金额可以变为负数。---## 结算### 达标条件：```textCurrentMoney >= 300```显示：- 恭喜过关- 当前金额- 升级为豪华跑车- 豪华跑车展示- 重新开始- 返回主菜单### 未达标条件：```textCurrentMoney < 300```显示：- 金额不足- 当前金额- 需要达到 300 才能升级- 重新挑战- 返回主菜单---## 不开发内容- 多关卡- 车库- 商店- 广告- 排行榜- 登录- 多人模式- 真实品牌车辆

> 来源：前哨科技特训营（王煜全）· AI 小课要点 + 逐字稿提取。

## 本目录相邻

- 上一篇：[[5-16 如何用AI做歌曲翻唱：改变曲风和音色]]
- 下一篇：[[5-18 如何从零搭建AI Agent智能体]]

## 全文


> 系列：前哨AI小课 · 第五季（共 26 讲）
> 讲次：5-17 · 直播日期：2026-06-28
> 来源：前哨科技特训营 · AI小课（讲师 & 制作人 Tina，创新地图 VP）
> 索引：[[前哨AI小课第五季]]
> 整理：由《2026.8.30-【前哨AI小课】第五季要点总结.docx》转换，图文均来自原稿

---

## 【主要内容】

### Godot游戏引擎介绍

### Loop Engineering循环工程介绍

如何形成自动开发闭环

### 用ClaudeCode+Godot+Loop工程 开发游戏

### 实操案例：开发3D赛车游戏

## 【直播/回放地址】

https://apps2x1w9ld7667.h5.xet.pomoho.com/v4/course/alive/l_6a3baac3e4b0694c5bdce9ff?app_id=apps2X1w9ld7667&alive_mode=0&pro_id=p_69a525f9e4b0694c5b905323&type=2

## 【课前准备】

- 科学上网
- ClaudeCode(学完第三节课)

- 安装Godot游戏引擎

https://godotengine.org/

![5-17 如何用ClaudeCode+Godot开发游戏 配图](/kb-media/qianshao5/5-17/01.png)

![5-17 如何用ClaudeCode+Godot开发游戏 配图](/kb-media/qianshao5/5-17/02.png)

## 一、Godot游戏引擎介绍

Godot 是一款完全免费、开源且功能全面的跨平台游戏引擎，它专为独立开发者、小型团队及教育项目设计，支持从 2D 到 3D 游戏的完整开发流程，其核心优势在于轻量、清晰、易迭代的架构。

该引擎提供独立的 2D 工作流，基于像素坐标系统，渲染高效，特别适合像素风、平台跳跃、卡牌等 2D 游戏；同时自 4.0 版本起引入 Vulkan 渲染后端，3D 表现力显著提升，可满足中等规模 3D 项目需求。

- 适合快速原型开发和教学使用。可在 Windows、macOS、Linux 上运行，并支持导出至 Android、iOS、Web、UWP 等多平台。

### 下载地址：

https://godotengine.org/download

### windows安装选择下图：

![5-17 如何用ClaudeCode+Godot开发游戏 配图](/kb-media/qianshao5/5-17/03.png)

### 解压缩后，双击下图exe文件打开：

![5-17 如何用ClaudeCode+Godot开发游戏 配图](/kb-media/qianshao5/5-17/04.png)

### 如果遇到window提示词阻止运行，点击更多-》仍要运行

![5-17 如何用ClaudeCode+Godot开发游戏 配图](/kb-media/qianshao5/5-17/05.png)

## 二、Loop Engineering循环工程介绍

### 什么是Loop Engineering循环工程

![5-17 如何用ClaudeCode+Godot开发游戏 配图](/kb-media/qianshao5/5-17/06.png)

![5-17 如何用ClaudeCode+Godot开发游戏 配图](/kb-media/qianshao5/5-17/07.png)

![5-17 如何用ClaudeCode+Godot开发游戏 配图](/kb-media/qianshao5/5-17/08.png)

## 三、项目实操：用ClaudeCode+Godot+Loop工程，开发 3D游戏

### 1、整体思路

![5-17 如何用ClaudeCode+Godot开发游戏 配图](/kb-media/qianshao5/5-17/09.png)

### 安装Godot MCP

- 在D盘的 tinaproject文件夹里，新建一个文件夹叫：LoopRacer

D:\tinaproject\LoopRacer

要求路径全英文，不要有中文。

### 启动ClaudeCode后，输入提示词

### 提示词：

我已经把Godot安装在【D:\program\Godot_v4.7-stable_win64】 ，请你现在安装Godot MCP

注：括号里的godot地址，需要跟据你自己电脑实际地址填写，看课程直播/回放如何获得路径。

![5-17 如何用ClaudeCode+Godot开发游戏 配图](/kb-media/qianshao5/5-17/10.png)

![5-17 如何用ClaudeCode+Godot开发游戏 配图](/kb-media/qianshao5/5-17/11.png)

关闭claudecode 然后重新打开，才能生效。

### 输入 /mcp， 如下显示Godot mcp已经连接成功

![5-17 如何用ClaudeCode+Godot开发游戏 配图](/kb-media/qianshao5/5-17/12.png)

### ESC退出，回到对话框

### 开启acceptEdits 模式：

可以自动批准工作目录内的文件创建和编辑

在输入框里按 Shift + Tab 循环切换权限模式，切到显示 ⏵⏵ accept edits on

![5-17 如何用ClaudeCode+Godot开发游戏 配图](/kb-media/qianshao5/5-17/13.png)

### 用Godot创建新项目

在D:\tinaproject\TinaCar  创建新的赛车项目叫：TinaCar

![5-17 如何用ClaudeCode+Godot开发游戏 配图](/kb-media/qianshao5/5-17/14.png)

### 撰写让CC自己开发和测试、迭代的md文档

（LOOP工程思维实践）

可以和Chatgpt聊一下你的开发需求，让GPT帮你写。

### 提示词参考：

我要用ClaudeCode+Godot MCP开发一个3D赛车游戏，玩法是xxxxx，

帮我写一套md文档：包括PRD文档，Claude md，Task md、TEST_PLAN等。

我需要claudecode读这些文件后自己开始开发、测试的循环，不是我每次一步步告诉他。现在给我这套md文档，供我下载。

### md文档下载：

百度网盘链接: https://pan.baidu.com/s/1TedU-jdtufQRrR9qL8WBIA?pwd=tgr1

提取码: tgr1

![5-17 如何用ClaudeCode+Godot开发游戏 配图](/kb-media/qianshao5/5-17/15.png)

把上面的所有md文档下载，解压缩，

粘贴到D:\tinaproject\TinaCar里。

例如PRD文档为如下：

# 一关汽车加减钱跑酷游戏开发需求文档## 项目目标开发一款 3D 汽车跑酷游戏。玩家驾驶普通车自动向前行驶，通过左右移动选择不同数学门，使当前金额增加、减少、乘倍或除倍。游戏只开发 1 个关卡。到达终点后：- 当前金额 >= 300：显示“升级为豪华跑车”结算页面。- 当前金额 < 300：显示“金额不足”结算页面。当前金额允许为负数。---## 核心玩法玩家只能左右移动。车辆自动前进。支持：- A / D- ← / →- 鼠标拖拽- 触摸拖拽车辆不能离开赛道边界。---## 金额系统每局开始：```textCurrentMoney = 0```金额显示位置：- HUD- 汽车上方金额允许为负数。例如：```text0 - 20 = -20-50 × 2 = -100-90 ÷ 3 = -30```---## 数学门支持四种门：| 类型 | 显示 | 计算 ||---|---|---|| 加钱 | +50 | CurrentMoney += 50 || 减钱 | -50 | CurrentMoney -= 50 || 乘法 | ×2 | CurrentMoney *= 2 || 除法 | ÷2 | CurrentMoney = floor(CurrentMoney / 2) |---## 双门机制每组门有左门和右门。玩家只能选择一个。同一组门只能触发一次。未选择的门不生效。---## 关卡配置道路长度：```text160m```目标金额：```text300```数学门配置：| 门组 | 左门 | 右门 ||---|---|---|| 1 | +20 | -20 || 2 | +50 | -50 || 3 | ×2 | +80 || 4 | -100 | +120 || 5 | ×3 | ÷2 || 6 | +150 | -150 || 7 | ×2 | -200 || 8 | +300 | ÷3 |障碍物：```text10 个```每次碰撞：```textCurrentMoney -= 20```金额可以变为负数。---## 结算### 达标条件：```textCurrentMoney >= 300```显示：- 恭喜过关- 当前金额- 升级为豪华跑车- 豪华跑车展示- 重新开始- 返回主菜单### 未达标条件：```textCurrentMoney < 300```显示：- 金额不足- 当前金额- 需要达到 300 才能升级- 重新挑战- 返回主菜单---## 不开发内容- 多关卡- 车库- 商店- 广告- 排行榜- 登录- 多人模式- 真实[[品牌]]车辆

```

# 一关汽车加减钱跑酷游戏开发需求文档

## 项目目标
开发一款 3D 汽车跑酷游戏。
玩家驾驶普通车自动向前行驶，通过左右移动选择不同数学门，使当前金额增加、减少、乘倍或除倍。
游戏只开发 1 个关卡。
到达终点后：
- 当前金额 >= 300：显示“升级为豪华跑车”结算页面。
- 当前金额 < 300：显示“金额不足”结算页面。

当前金额允许为负数。
---

## 核心玩法
玩家只能左右移动。
车辆自动前进。
支持：
- A / D
- ← / →
- 鼠标拖拽
- 触摸拖拽

车辆不能离开赛道边界。
---

## 金额系统
每局开始：
```text
CurrentMoney = 0
```
金额显示位置：
- HUD
- 汽车上方

金额允许为负数。
例如：
```text
0 - 20 = -20
-50 × 2 = -100
-90 ÷ 3 = -30
```
---

## 数学门
支持四种门：
| 类型 | 显示 | 计算 |
|---|---|---|
| 加钱 | +50 | CurrentMoney += 50 |
| 减钱 | -50 | CurrentMoney -= 50 |
| 乘法 | ×2 | CurrentMoney *= 2 |
| 除法 | ÷2 | CurrentMoney = floor(CurrentMoney / 2) |
---

## 双门机制
每组门有左门和右门。
玩家只能选择一个。
同一组门只能触发一次。
未选择的门不生效。
---

## 关卡配置
道路长度：
```text
160m
```
目标金额：
```text
300
```
数学门配置：
| 门组 | 左门 | 右门 |
|---|---|---|
| 1 | +20 | -20 |
| 2 | +50 | -50 |
| 3 | ×2 | +80 |
| 4 | -100 | +120 |
| 5 | ×3 | ÷2 |
| 6 | +150 | -150 |
| 7 | ×2 | -200 |
| 8 | +300 | ÷3 |
障碍物：
```text
10 个
```
每次碰撞：
```text
CurrentMoney -= 20
```
金额可以变为负数。
---

## 结算

### 达标
条件：
```text
CurrentMoney >= 300
```
显示：
- 恭喜过关
- 当前金额
- 升级为豪华跑车
- 豪华跑车展示
- 重新开始
- 返回主菜单

### 未达标
条件：
```text
CurrentMoney < 300
```
显示：
- 金额不足
- 当前金额
- 需要达到 300 才能升级
- 重新挑战
- 返回主菜单

---

## 不开发内容
- 多关卡
- 车库
- 商店
- 广告
- 排行榜
- 登录
- 多人模式
- 真实品牌车辆

```

### 启动ClaudeCode

LOOP工程思路的提示词案例

### 提示词：

请先阅读项目根目录中的所有 Markdown 文档，包括但不限于：* README.md* PRD.md* CLAUDE.md* TASK.md* ARCHITECTURE.md* GAME_RULES.md* ASSETS.md* TEST_PLAN.md* CHANGELOG.md阅读完成后，请自行制定开发计划，并开始持续开发。你的工作方式如下：1. 根据 PRD 和 TASK，自行决定开发顺序，不需要等待我确认。2. 每次只实现一个可以独立验证的功能，不要同时开发多个大型系统。3. 每完成一个功能后：   * 更新 TASK.md（TODO → IN PROGRESS → DONE）   * 更新 CHANGELOG.md   * 运行项目并修复编译或运行错误   * 根据 TEST_PLAN.md 对刚完成的功能进行验证   * 如果测试失败，继续修复直到通过。4. 当前功能通过测试后，再自动开始下一个功能。5. 在整个开发过程中，始终保证项目保持可运行状态。6. 不实现 PRD 中未定义的功能。7. 不重构已稳定运行的代码，除非影响后续开发。8. 优先完成一个完整可玩的 MVP，再进行视觉和体验优化。只有在以下情况才暂停并询问我：* PRD 存在冲突或无法确定需求；* 必须做影响整体架构的重要决策；* 缺少必要资源且无法继续；* Godot 或 MCP 出现无法自动解决的问题。除此之外，请持续自主完成整个项目。每完成一个功能，仅输出：* 本次完成内容* 修改的文件* 测试结果* 当前总体完成百分比* 下一步准备开发什么直到整个 PRD 全部完成为止。

```
请先阅读项目根目录中的所有 Markdown 文档，包括但不限于：
* README.md
* PRD.md
* CLAUDE.md
* TASK.md
* ARCHITECTURE.md
* GAME_RULES.md
* ASSETS.md
* TEST_PLAN.md
* CHANGELOG.md
阅读完成后，请自行制定开发计划，并开始持续开发。
你的工作方式如下：
1. 根据 PRD 和 TASK，自行决定开发顺序，不需要等待我确认。
2. 每次只实现一个可以独立验证的功能，不要同时开发多个大型系统。
3. 每完成一个功能后：
* 更新 TASK.md（TODO → IN PROGRESS → DONE）
* 更新 CHANGELOG.md
* 运行项目并修复编译或运行错误
* 根据 TEST_PLAN.md 对刚完成的功能进行验证
* 如果测试失败，继续修复直到通过。
4. 当前功能通过测试后，再自动开始下一个功能。
5. 在整个开发过程中，始终保证项目保持可运行状态。
6. 不实现 PRD 中未定义的功能。
7. 不重构已稳定运行的代码，除非影响后续开发。
8. 优先完成一个完整可玩的 MVP，再进行视觉和体验优化。
只有在以下情况才暂停并询问我：
* PRD 存在冲突或无法确定需求；
* 必须做影响整体架构的重要决策；
* 缺少必要资源且无法继续；
* Godot 或 MCP 出现无法自动解决的问题。
除此之外，请持续自主完成整个项目。
每完成一个功能，仅输出：
* 本次完成内容
* 修改的文件
* 测试结果
* 当前总体完成百分比
* 下一步准备开发什么
直到整个 PRD 全部完成为止。
```

![5-17 如何用ClaudeCode+Godot开发游戏 配图](/kb-media/qianshao5/5-17/16.png)

![5-17 如何用ClaudeCode+Godot开发游戏 配图](/kb-media/qianshao5/5-17/17.png)

![5-17 如何用ClaudeCode+Godot开发游戏 配图](/kb-media/qianshao5/5-17/18.png)

![5-17 如何用ClaudeCode+Godot开发游戏 配图](/kb-media/qianshao5/5-17/19.png)

![5-17 如何用ClaudeCode+Godot开发游戏 配图](/kb-media/qianshao5/5-17/20.png)

![5-17 如何用ClaudeCode+Godot开发游戏 配图](/kb-media/qianshao5/5-17/21.png)

![5-17 如何用ClaudeCode+Godot开发游戏 配图](/kb-media/qianshao5/5-17/22.png)

### 打开Godot，点击运行

![5-17 如何用ClaudeCode+Godot开发游戏 配图](/kb-media/qianshao5/5-17/23.png)

功能和逻辑测试，如果感觉游戏难度不合适可以让CC更改参数。

![5-17 如何用ClaudeCode+Godot开发游戏 配图](/kb-media/qianshao5/5-17/24.png)

### 7、做游戏美术

（小车3D模型、UI美化等）

### 提示词：

- 超级酷的黄色赛车，透明背景
- （1）腾讯混元（送免费积分）：
- https://3d.hunyuan.tencent.com/
- 为了游戏性能，建议面数：选择50k

![5-17 如何用ClaudeCode+Godot开发游戏 配图](/kb-media/qianshao5/5-17/25.png)

- （2）Tripo3D（送免费积分）
- https://studio.tripo3d.ai/

![5-17 如何用ClaudeCode+Godot开发游戏 配图](/kb-media/qianshao5/5-17/26.png)

![5-17 如何用ClaudeCode+Godot开发游戏 配图](/kb-media/qianshao5/5-17/27.png)

![5-17 如何用ClaudeCode+Godot开发游戏 配图](/kb-media/qianshao5/5-17/01.png)

![5-17 如何用ClaudeCode+Godot开发游戏 配图](/kb-media/qianshao5/5-17/02.png)

---

## 反向链接

> 以下页面正向链接到本页（双向链接的另一半）。

- **AI小课**：[[5-16 如何用AI做歌曲翻唱：改变曲风和音色]], [[5-18 如何从零搭建AI Agent智能体]], [[5-16 如何用AI做歌曲翻唱：改变曲风和音色]], [[5-18 如何从零搭建AI Agent智能体]]