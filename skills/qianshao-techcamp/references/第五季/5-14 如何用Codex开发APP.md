# 5-14 如何用Codex开发APP

> 来源：前哨科技特训营（王煜全）· AI 小课要点 + 逐字稿提取。

## 本目录相邻

- 上一篇：[[5-13 如何用Codex开发AI应用]]
- 下一篇：[[5-15 如何用ClaudeCode开发微信小程序]]

## 全文


> 系列：前哨AI小课 · 第五季（共 26 讲）
> 讲次：5-14 · 直播日期：2026-06-07
> 来源：前哨科技特训营 · AI小课（讲师 & 制作人 Tina，创新地图 VP）
> 索引：[[前哨AI小课第五季]]
> 整理：由《2026.8.30-【前哨AI小课】第五季要点总结.docx》转换，图文均来自原稿

---

## 【主要内容】

### 如何用Codex的电脑操控功能

### 如何用ChatGPT设计APP页面

### 如何用Codex开发APP

### 实操案例：连锁理发店预约APP

### 搭建安卓开发环境、开发安卓APP

## 【直播/回放地址】

https://apps2x1w9ld7667.h5.xet.pomoho.com/v4/course/alive/l_6a1e7740e4b0694c5bcec665?app_id=apps2X1w9ld7667&alive_mode=0&pro_id=p_69a525f9e4b0694c5b905323&type=2

## 【课前准备】

- 科学上网
- 登陆ChatGPT：
- https://chatgpt.com/
- 学完第3节课、13节课

- 安装Android Studio

https://developer.android.google.cn/studio/releases?hl=zh-cn

## 一、如何用Codex的电脑操控功能

点击左下角设置，进入：电脑操控，如图打开 任意应用 和 GoogleChrome

![5-14 如何用Codex开发APP 配图](/kb-media/qianshao5/5-14/01.png)

![5-14 如何用Codex开发APP 配图](/kb-media/qianshao5/5-14/02.png)

### 然后在Codex对话框里，输入：

### 提示词：

### 打开xxx软件，执行任务：xxxx

### 打开xxx网站，执行任务：xxxx

## 二、如何用ChatGPT设计APP页面

### 提示词：

跟据这个内容，设计APP的页面，开发一个“连锁理发店预约系统”。

包含两个端：客户使用的安卓App：Tina丝域美发（Android端）和商家使用的管理后台（Web端）。

项目背景： 目标城市：北京。

业务规模：共有5家连锁门店，每家门店配置4名理发师。

核心需求：客户可以按门店查找理发师并预约；管理员可以在后台管理门店、理发师和查看预约。

![5-14 如何用Codex开发APP 配图](/kb-media/qianshao5/5-14/03.png)

![5-14 如何用Codex开发APP 配图](/kb-media/qianshao5/5-14/04.png)

## 三、如何用Codex开发APP

### 实操案例：搭建安卓开发环境、开发安卓APP

![5-14 如何用Codex开发APP 配图](/kb-media/qianshao5/5-14/05.png)

![5-14 如何用Codex开发APP 配图](/kb-media/qianshao5/5-14/06.png)

### 安装Android Studio：

- https://developer.android.google.cn/studio/releases?hl=zh-cn

### 打开计划模式

![5-14 如何用Codex开发APP 配图](/kb-media/qianshao5/5-14/07.png)

### 提示词：

开发一个“连锁理发店预约系统”，包含两个端：

- 客户使用的安卓App：Tina丝域美发（Android端），

2、商家使用的管理后台（Web端）

APP和后端页面样式：

按照 APP设计.png和 管理后台.png

目标城市：北京。

业务规模：共有5家连锁门店，每家门店配置4名理发师。

核心需求：客户可以按门店查找理发师并预约；管理员可以在后台管理门店、理发师和查看预约。

![5-14 如何用Codex开发APP 配图](/kb-media/qianshao5/5-14/08.png)

![5-14 如何用Codex开发APP 配图](/kb-media/qianshao5/5-14/09.png)

![5-14 如何用Codex开发APP 配图](/kb-media/qianshao5/5-14/10.png)

![5-14 如何用Codex开发APP 配图](/kb-media/qianshao5/5-14/11.png)

### 提示词：

我已经安装了androidstudio并打开了

![5-14 如何用Codex开发APP 配图](/kb-media/qianshao5/5-14/12.png)

**连锁理发店预约系统实施计划（更新版）**

**Summary**

从零搭建一个 monorepo：`Expo React Native` 做安卓 App，`React + Vite` 做商家后台，`Node.js + Express + SQLite` 做统一后端。首版做可演示 MVP：北京 5 家门店、每店 4 名理发师，支持客户预约和后台管理。

**Key Changes**

- `apps/mobile`：Tina丝域美发 Android App，按 `APP设计.png` 实现首页、门店列表、理发师列表、预约页、我的预约。

- `apps/admin`：后台 Web，按 `管理后台.png` 实现仪表盘、门店管理、理发师管理、预约管理。

- `apps/api`：Express + SQLite，提供门店、理发师、服务项目、预约的 CRUD 和预约状态管理。

- `packages/shared`：共享类型、预约状态枚举、接口 DTO。

- 安卓验证：

- 使用本机 Android SDK：`C:\Users\tina\AppData\Local\Android\Sdk`。

- 优先用 Android Studio 创建一个模拟器，例如 Pixel 7 / API 35。

- 终端命令使用 SDK 绝对路径或后续配置环境变量。

- PowerShell 使用 `npm.cmd`，避免 `npm.ps1` 执行策略问题。

**Core Rules**

- 同一理发师同一天同一时间段不能被重复预约。

- `pending`、`confirmed`、`completed` 占用档期；`cancelled` 不占用档期。

- 后台修改门店、理发师、预约状态后，App 查询结果同步变化。

- 首版不做支付、短信、真实地图、真实登录权限，只保留必要 UI 入口和本地演示数据。

**Test Plan**

- API：验证初始化数据为 5 家门店、20 名理发师；预约创建、重复预约拦截、取消后释放档期。

- App：完整走通首页到预约成功，再到“我的预约”查看、取消、改期。

- 后台：门店/理发师编辑生效，预约筛选、确认、取消可用。

- 安卓：在 Android Studio 模拟器中运行 App，确认页面渲染、接口请求、预约流程可用。

**Assumptions**

- 继续采用你之前确认的方案：React Native APK、本地后端 + SQLite、可演示 MVP。

- Android Studio 已安装；但当前还需补模拟器或环境变量配置。

- 默认门店：朝阳店、海淀店、西城店、丰台店、通州店。

注：如果遇到需要下载前端依赖等内容显示超时，则用下面提示词解决。

### 提示词：

我有clash软件，端口号7890，你可以访问外网下载。

### 注：如果显示沙箱拦截网络，解决方法：

### 设置为：完全访问权限

![5-14 如何用Codex开发APP 配图](/kb-media/qianshao5/5-14/13.png)

![5-14 如何用Codex开发APP 配图](/kb-media/qianshao5/5-14/14.png)

![5-14 如何用Codex开发APP 配图](/kb-media/qianshao5/5-14/15.png)

打开后台，可以测试。

![5-14 如何用Codex开发APP 配图](/kb-media/qianshao5/5-14/16.png)

![5-14 如何用Codex开发APP 配图](/kb-media/qianshao5/5-14/17.png)

按照Codex的引导，去安装各种需要的环境，并设置Android Studio，得到如下手机模拟运行图：

![5-14 如何用Codex开发APP 配图](/kb-media/qianshao5/5-14/18.png)

![5-14 如何用Codex开发APP 配图](/kb-media/qianshao5/5-14/19.png)

![5-14 如何用Codex开发APP 配图](/kb-media/qianshao5/5-14/20.png)

![5-14 如何用Codex开发APP 配图](/kb-media/qianshao5/5-14/21.png)

### 提示词：

我要把后台部署到云服务器上，你给我几个中国和国外服务器选项。

注：服务器我用的是fly.io，数据库用的是Supabase：https://supabase.com/

### 提示词：

### 我要把这个APP发布到安卓市场，让别人可以下载使用，怎么做？

---

## 反向链接

> 以下页面正向链接到本页（双向链接的另一半）。

- **AI小课**：[[5-13 如何用Codex开发AI应用]], [[5-15 如何用ClaudeCode开发微信小程序]]