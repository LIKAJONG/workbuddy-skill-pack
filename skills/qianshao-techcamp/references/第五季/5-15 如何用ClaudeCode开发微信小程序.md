# 5-15 如何用ClaudeCode开发微信小程序

> 来源：前哨科技特训营（王煜全）· AI 小课要点 + 逐字稿提取。

## 本目录相邻

- 上一篇：[[5-14 如何用Codex开发APP]]
- 下一篇：[[5-16 如何用AI做歌曲翻唱：改变曲风和音色]]

## 全文


> 系列：前哨AI小课 · 第五季（共 26 讲）
> 讲次：5-15 · 直播日期：2026-06-14
> 来源：前哨科技特训营 · AI小课（讲师 & 制作人 Tina，创新地图 VP）
> 索引：[[前哨AI小课第五季]]
> 整理：由《2026.8.30-【前哨AI小课】第五季要点总结.docx》转换，图文均来自原稿

---

## 【主要内容】

## 一、准备开发环境

微信小程序账号和 AppID、安装微信开发者工具、ClaudeCode

## 二、用ChatGPT设计小程序页面

## 三、用ClaudeCode开发小程序前端和管理后台

### 实操案例：连锁美发店预约系统

## 【直播/回放地址】

https://apps2x1w9ld7667.h5.xet.pomoho.com/v4/course/alive/l_6a28fd9fe4b0694c5bd3e5a6?app_id=apps2X1w9ld7667&alive_mode=0&pro_id=p_69a525f9e4b0694c5b905323&type=2

## 【课前准备】

- 科学上网
- 登陆ChatGPT：
- https://chatgpt.com/
- 学完第3节课
- 安装微信开发者工具

https://developers.weixin.qq.com/miniprogram/dev/devtools/download.html

## 一、准备开发环境

### 1、注册微信小程序账号并获取 AppID

地址:https://mp.weixin.qq.com/cgi-bin/wx

- （发布小程序时需要 AppID 和Secret 如下图，如果只是学习和调试，可以先用测试号或临时开发方式）

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/01.png)

- 正式发行小程序，才需要【备案】，如果开发练手不需要。

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/02.png)

### 2、安装微信开发者工具

- https://developers.weixin.qq.com/miniprogram/dev/devtools/download.html

### 认识小程序核心文件结构：

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/03.png)

微信小程序的代码结构具有高度的规范性和模块化特征。一个典型的小程序项目通常由全局文件、页面文件、组件文件、工具函数和静态资源等部分组成。

（1）全局文件

项目根目录下的全局文件负责整个小程序的初始化、全局配置和全局样式：

- app.js：小程序的全局逻辑入口文件，通常用于处理小程序的启动、登录态、全局数据等。
- app.json：小程序的全局配置文件，负责注册所有页面路径、配置窗口样式、底部 tabBar、网络超时时间等全局行为。
- app.wxss：小程序的全局样式文件，里面定义的样式可以影响全局所有页面。

（2）页面文件（Pages）

pages 目录用来存放小程序的所有页面。官方建议每个页面以单独的文件夹存在，且每个页面由四个具有相同路径与文件名的核心文件组成：

- .wxml（WeiXin Markup Language）：页面的模板结构文件，类似于网页开发中的 HTML，用于构建页面的结构和布局。
- .wxss（WeiXin Style Sheets）：页面的样式表文件，类似于 CSS，用于定义当前页面的样式（支持独有的 rpx 响应式单位）。
- .js：页面的脚本逻辑文件，用来定义页面的数据（data）、事件处理函数以及页面的生命周期逻辑。
- .json：页面的配置文件，用来配置当前页面的窗口外观（如导航栏标题、颜色等），页面级的配置会覆盖 app.json 中的全局配置。

（3）组件文件（Components）

components 目录用来存放自定义组件。自定义组件同样由 .json、.wxml、.wxss 和 .js 四个文件组成。

- 在组件的 .json 文件中，需要将 component 字段设为 true 来声明这是一个自定义组件。
- 在组件的 .js 文件中，需要使用 Component() 构造器来注册组件，并定义组件的属性（properties）、内部数据和自定义方法。

（4）工具与配置文件

- utils 目录：用来存放工具性质的模块代码，例如自定义的格式化时间函数、网络请求封装等。
- project.config.json：项目配置文件，用来记录开发者工具所做的个性化配置（如 AppID、编译设置等），不参与云端部署。
- sitemap.json：用来配置小程序及其页面是否允许被微信索引，影响小程序在微信搜索中的曝光。

（5）静态资源（Assets）

- assets 目录：通常用来存放项目所需的静态资源，如图片（images）、字体等文件。

### 安装和配置ClaudeCode

（见第3节课）

## 二、用ChatGPT设计小程序页面

### 提示词：

跟据这个内容，设计微信小程序的页面：

开发一个“连锁理发店预约系统”，包含两个端：

- 客户使用的微信小程序：Tina丝域美发，

2、商家使用的管理后台（Web端）

小程序前端和后端页面样式：

按照：小程序前端.png和 后台管理系统.png

目标城市：北京。

业务规模：共有5家连锁门店，每家门店配置4名理发师。

核心需求：客户可以按门店查找理发师并预约；管理员可以在后台管理门店、理发师和查看预约。理发师的头像可以上传图像并保存。

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/04.png)

得到设计图：

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/05.png)

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/06.png)

## 三、用ClaudeCode开发小程序前端和管理后台

### 实操案例：连锁美发店预约系统

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/07.png)

### 连锁美发店的线上预约系统，由三部分组成：

顾客用的微信小程序、店长用的管理后台网页、以及背后处理数据的服务器

### 1. 微信小程序（顾客用的）

顾客打开微信，进入小程序，选门店 → 选发型师和时间 → 选服务项目 → 填姓名手机号 → 完成预约。整个过程像点外卖一样简单，不用注册账号，填一次手机号以后都自动记住。

### 2. 管理后台（店长用的）

这是一个普通网页，店长在电脑浏览器里打开，可以管理门店信息、发型师资料（包括上传头像）、服务价目表，以及查看和处理所有预约订单。

### 3. 后端服务器（处理数据）

顾客下单、店长查数据，两边的请求都发给这个"中间人"，它负责存储和处理所有数据，24小时在线待命。

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/08.png)

### 各个组件是什么，用来干嘛？

### 🟢 微信云托管 — 后端的"房子"

你可以把它理解成：你租了一台服务器来跑你的程序，但你不用自己买电脑、装系统、维护硬件。微信云托管帮你把这些全包了，你只需要把写好的代码上传，它自动帮你运行起来，随时能对外服务。

另外有个特别之处：小程序通过微信的"内部通道"直接和云托管通信，不需要把服务器地址注册到白名单，对个人开发者非常友好，省去了网站备案的麻烦。

### 🟢 Supabase — 数据库的"仓库"

数据库就是存数据的地方。所有门店信息、发型师资料、顾客记录、预约订单，都放在这里。Supabase是一个云端数据库服务，它帮你管理数据的存储，有免费套餐，而且你在全球任何地方都能访问它。

类比一下：如果后端服务器是餐厅的收银员，那 Supabase 就是餐厅的账本仓库，收银员负责记账、查账，账本放在仓库里。

### 🟢 Vercel — 管理后台的"展示橱窗"

管理后台是一个网页。Vercel 是一个专门帮你把网页"挂到互联网上"的平台，免费、快速，只要你把代码上传，它自动生成一个网址。

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/09.png)

### 如果把整个系统比喻成一家餐厅：

- Vercel 上的管理后台 = 菜单、点餐平板（只是个展示界面，本身不做饭）

- 微信云托管的后端 = 厨房（真正处理订单、做菜、管理库存）

- Supabase 数据库 = 食材仓库（厨房才能进去拿东西）

- 微信小程序 = 顾客手机上的外卖 App（另一个点餐入口）

菜单平板（管理后台）看起来能"管理"很多东西，但它本身什么都做不了——它只是把你的操作发给厨房（后端），由厨房去真正执行。

### 初始提示词：

开启plan模式，开发一个“连锁理发店预约系统”，包含两个端：1、 客户使用的微信小程序：Tina丝域美发，2、商家使用的管理后台（Web端） 小程序前端和后端页面样式：按照：小程序前端.png和 后台管理系统.png目标城市：北京。业务规模：共有5家连锁门店，每家门店配置4名理发师。核心需求：客户可以按门店查找理发师并预约；管理员可以在后台管理门店、理发师和查看预约。理发师的头像可以上传图像并保存。

```
开启plan模式，开发一个“连锁理发店预约系统”，包含两个端：
1、 客户使用的微信小程序：Tina丝域美发，
2、商家使用的管理后台（Web端）
小程序前端和后端页面样式：
按照：小程序前端.png和 后台管理系统.png
目标城市：北京。
业务规模：共有5家连锁门店，每家门店配置4名理发师。
核心需求：客户可以按门店查找理发师并预约；管理员可以在后台管理门店、理发师和查看预约。理发师的头像可以上传图像并保存。
```

### 迭代后的提示词：

## 一、项目背景与目标**业务场景**：连锁美发店（5 家门店、20 位发型师）的线上预约系统，替代电话/微信手动排班。**三端产品**：| 端 | 用户 | 核心动作 ||---|---|---|| 微信小程序 | 顾客 | 选门店 → 选发型师+时间 → 选项目 → 填姓名手机号 → 下单 || 管理后台（Web） | 店长/运营 | 管门店、管发型师（含头像）、管服务项目、查看/处理预约 || 后端 API | 两端调用 | 数据持久化、业务逻辑、鉴权 |**核心约束**：- 小程序是**个人主体**，不能使用需要企业资质的服务- 顾客**免微信登录**，填手机号下单即可- 头像在真机免域名白名单显示---## 二、技术栈选型### 后端：Node.js + Express + PostgreSQL```server/├── src/│   ├── app.js        # 路由注册（/api/admin/* 和 /api/m/*）│   ├── db.js         # 数据库连接（pg-mem 内存库 / 真实 PG 自动切换）│   ├── repo.js       # 数据访问层（Stores/Barbers/Appointments/Services）│   ├── schema.sql    # 建表 DDL│   ├── seed.js       # 初始化数据│   ├── auth.js       # JWT 鉴权（管理员 + 顾客两套）│   ├── services.js   # 价目表（现已改为数据库表）│   └── slots.js      # 时段计算└── Dockerfile        # 云托管容器镜像```**选型理由**：- Express 轻量，适合中小规模 API- PostgreSQL 支持唯一索引防重复预约（核心业务约束）- `db.js` 双模式设计：无 `DATABASE_URL` 时启动 pg-mem 内存库，开发零配置；有时连真实 PG，一行切换### 管理后台：Vue 3 + Vite + ECharts```admin-web/├── src/│   ├── api.js           # axios 封装（自动带 token，401 踢回登录）│   ├── router.js        # Hash 路由（无需服务器重写配置）│   ├── style.css        # 全局暖色设计令牌│   └── views/│       ├── Dashboard.vue  # 5 统计卡 + 3 图表 + 门店排行│       ├── Stores.vue     # 门店 CRUD│       ├── Barbers.vue    # 发型师 CRUD + 头像上传│       ├── Services.vue   # 服务项目 CRUD│       └── Appointments.vue # 预约查看/处理├── .env.production      # VITE_API_BASE=云托管公网域名└── vercel.json          # Vercel 部署配置```**选型理由**：- Vue 3 + Vite 开发体验好，构建快- Hash 路由部署到 Vercel 免重写配置- ECharts 图表成熟，已有依赖### 小程序：微信原生（WXML + JS）```miniprogram/├── app.js               # wx.cloud.init 初始化├── config.js            # cloudEnv + cloudService 配置├── utils/│   ├── api.js           # wx.cloud.callContainer 封装（GET 自动重试）│   └── booking.js       # 下单草稿 + 顾客信息持久化└── pages/    ├── index/           # 首页（hero + 快捷入口 + 附近门店）    ├── stores/          # 门店列表    ├── store-detail/    # 门店详情（含发型师头像列表）    ├── stylists/        # 发型师列表 + 日期时段（合并页）    ├── stylist-detail/  # 发型师详情 + 作品集    ├── services/        # 选服务项目    ├── confirm/         # 填姓名手机号确认    ├── success/         # 预约成功    └── appointments/    # 我的预约（手机号查询）```**选型理由**：- 个人主体小程序，`wx.cloud.callContainer` 走微信内部通道，**免服务器域名备案**- 原生框架无额外构建配置，小程序审核更稳定### 部署架构```顾客手机（微信小程序）    │  wx.cloud.callContainer（内部通道）    ▼微信云托管（Node.js 容器，端口 80）    │  DATABASE_URL    ▼Supabase PostgreSQL（云数据库，免费档）店长浏览器    │  HTTPS    ▼Vercel（admin-web 静态托管，免费）    │  VITE_API_BASE（云托管公网域名）    ▼微信云托管（同一个后端）```---## 三、数据库设计### 核心表```sql-- 门店stores(id, name, address, phone, open_hour, close_hour,       district, image_url, rating, distance_km)-- 发型师barbers(id, store_id, name, title, bio, active,        level, rating, review_count, specialties, works, avatar_url)-- 发型师头像（单独表，存 base64）barber_avatars(barber_id, content_type, data_base64, updated_at)-- 服务项目services(id, name, category, description, price,         duration_minutes, status)-- 顾客customers(id, openid, phone, name)-- 预约appointments(id, store_id, barber_id, customer_id,             date, slot, service, amount, status, note)-- 防重复：同一发型师+日期+时段只能有一条 booked 状态预约CREATE UNIQUE INDEX uniq_barber_slot_booked  ON appointments(barber_id, date, slot)  WHERE status = 'booked';```### 关键设计决策- **时段**用整点 `INTEGER`（10 = 10:00），API 层与 `HH:00` 字符串互转- **头像**以 base64 存库，接口返回 `data:image/png;base64,...` 内联地址，微信 `<image>` 免白名单直接显示- **服务项目**从代码内固定数组改为数据库表，支持后台增删改---## 四、接口设计### 两套接口前缀隔离| 前缀 | 调用方 | 鉴权 ||---|---|---|| `/api/m/*` | 微信小程序 | 免登录（手机号即身份） || `/api/admin/*` | 管理后台 | JWT（管理员账号密码） |### 小程序核心接口```GET  /api/m/stores                          # 门店列表GET  /api/m/stores/:id                      # 门店详情GET  /api/m/stylists?storeId=&category=     # 发型师列表GET  /api/m/stylists/:id                    # 发型师详情（含 base64 头像）GET  /api/m/services?category=              # 服务项目GET  /api/m/appointments/slots?stylistId=&date=  # 可约时段POST /api/m/appointments                    # 下单（手机号下单，免登录）GET  /api/m/appointments?phone=             # 查我的预约```### 管理后台核心接口```POST /api/admin/login                       # 管理员登录GET  /api/admin/stats                       # 概览统计GET/POST/PUT/DELETE /api/admin/stores       # 门店 CRUDGET/POST/PUT/DELETE /api/admin/barbers      # 发型师 CRUDPUT /api/admin/barbers/:id/avatar           # 上传头像（二进制）GET/POST/PUT/DELETE /api/admin/services     # 服务项目 CRUDGET /api/admin/appointments                 # 预约查询（多条件筛选）POST /api/admin/appointments/:id/status     # 标记完成/取消```---## 五、小程序预约流程```首页 └─> 门店列表 ──> 门店详情                    └─> 发型师列表（含日期+时段选择，合并页）                          └─> 发型师详情（可查作品集）                          └─> 选服务项目                                └─> 确认页（填姓名手机号，自动回填上次）                                      └─> 预约成功页我的预约（手机号查询，Tab）```**关键体验设计**：- 发型师选择和时间选择**合并为一页**（选完发型师直接展开日期/时段）- 顾客姓名手机号存独立持久化 key，**只填一次**，后续自动回填- GET 接口失败**自动重试 3 次**（递增退避），应对云托管冷启动---## 六、部署要点### 微信云托管（后端）**环境变量**：```NODE_ENV=productionDATABASE_URL=postgresql://用户:密码@主机:6543/postgresJWT_SECRET=（32位以上随机字符串）OTP_MODE=fixedOTP_FIXED_CODE=123456ADMIN_USERNAME=adminADMIN_PASSWORD=（强密码）```**注意事项**：- 端口填 **80**（Dockerfile 已设置）- 代码包只传 `server/` 目录（含 Dockerfile）- 最小实例数设为 **1**（避免冷启动）- `DATABASE_URL` 推荐用 Supabase **Transaction pooler**（端口 6543），不用直连### Vercel（管理后台）```bashcd admin-webnpx vercel --prod --scope 你的账号名````vercel.json` 已配置 framework/buildCommand/outputDirectory，部署时自动读取 `.env.production` 的 `VITE_API_BASE`。### 小程序发布- `callContainer` 免服务器域名备案，**不需要配置 request 合法域名**- 门店图用外链（如 unsplash），需在「downloadFile 合法域名」加对应域名- 审核类目：**生活服务 → 美容/美发**---## 七、从零复现的 AI 提示词模板以下提示词按开发顺序排列，每条均可直接粘贴给 AI 编程工具（Claude Code / Cursor 等）使用。---### 阶段 1：初始化后端```帮我创建一个 Node.js + Express 后端项目，用于美发预约系统。技术要求：- ESM 模块（package.json 里 "type": "module"）- 端口从环境变量 PORT 读取，默认 4000- 支持两种数据库模式：  - 有 DATABASE_URL 时连接真实 PostgreSQL（需配 SSL）  - 没有时用 pg-mem 内存库（开发零配置）- 启动时自动执行 schema.sql 建表- 项目结构：src/server.js, src/app.js, src/db.js, src/schema.sql数据库表：1. stores(id BIGSERIAL, name, address, phone, open_hour, close_hour, district, image_url, rating, distance_km)2. barbers(id BIGSERIAL, store_id FK, name, title, bio, active, level, rating, review_count, specialties TEXT, works TEXT, avatar_url)3. barber_avatars(barber_id PK FK, content_type, data_base64, updated_at)4. services(id BIGSERIAL, name, category, description, price, duration_minutes, status)5. customers(id BIGSERIAL, openid UNIQUE, phone UNIQUE, name)6. appointments(id BIGSERIAL, store_id FK, barber_id FK, customer_id FK, date TEXT, slot INTEGER, service TEXT, amount INTEGER, status TEXT DEFAULT 'booked', note TEXT)7. 唯一索引：appointments(barber_id, date, slot) WHERE status = 'booked'生成 src/schema.sql 和 src/db.js（含 connectDB / query / queryOne 三个导出函数）。```---### 阶段 2：数据访问层```在 src/repo.js 里实现数据访问层，导出以下对象：Stores: { all, byId, create, update, remove }Barbers: { byStoreActive, byId, list, create, update, remove }  - 查询时 LEFT JOIN barber_avatars，暴露 hasAvatar 和 avatarUpdatedAt  - mapBarber 输出同时包含 _id（兼容旧版）和 id（新版）  - specialties/works 是逗号分隔字符串，mapBarber 时解析为数组Services: { all, activeAll, byId, byName, create, update, remove }Customers: { ensure(phone), ensureByOpenid(openid), setName }Appointments: { create, byId, mine(customerId), byPhone(phone), setStatus, takenSlots, search }Avatars: { get(barberId), set(barberId, contentType, base64) }Stats: { summary, countByDate, rangeSummary, storeRanking, statusCounts, dailyTrend }所有 map 函数统一做 camelCase 映射。```---### 阶段 3：API 路由```在 src/app.js 里注册所有路由，分两个命名空间：【/api/m/* 小程序端，免登录】- GET /api/m/stores — 门店列表- GET /api/m/stores/:id — 门店详情- GET /api/m/stylists — 发型师列表（支持 storeId/category 过滤）  - 已上传头像的发型师，avatarUrl 从库里取 base64 拼成 data:image 内联地址- GET /api/m/stylists/:id — 发型师详情（同上处理头像）- GET /api/m/services — 服务项目（支持 category 过滤）- GET /api/m/appointments/slots?stylistId&date — 可约时段（返回 ["10:00","11:00"...] 字符串数组）- POST /api/m/appointments — 手机号下单（校验手机号格式；service 用 Services.byId 查价格；唯一索引冲突返回 409）- GET /api/m/appointments?phone= — 按手机号查预约时段说明：库里存整点 INTEGER，对外用 "HH:00" 字符串互转。状态说明：库里存 'booked'，对外翻译为 'pending'。【/api/admin/* 管理后台，需 JWT】- POST /api/admin/login — 账号密码登录- GET /api/admin/stats — 概览（todayAppointments/monthAppointments/monthRevenue/storeRanking/trend）- 门店 CRUD: GET/POST/PUT/DELETE /api/admin/stores- 发型师 CRUD: GET/POST/PUT/DELETE /api/admin/barbers（specialties/works 前端传数组，库存逗号分隔）- PUT /api/admin/barbers/:id/avatar — 上传头像（用 express.raw 接收二进制，存 base64 到 barber_avatars）- 服务项目 CRUD: GET/POST/PUT/DELETE /api/admin/services- GET /api/admin/appointments — 多条件查询（storeId/barberId/date/status）- POST /api/admin/appointments/:id/status — 更新状态```---### 阶段 4：Seed 数据```在 src/seed.js 里写初始化函数 ensureSeed({ force, withDemo })：- force=true 时清空所有表重新灌- 空库时自动灌：5 家北京门店（含 imageUrl/district/rating），每店 4 位发型师（含 avatarUrl/specialties/level/rating）- 初始服务项目：剪发¥58/洗剪吹¥88/护理¥168/烫发¥298/染发¥328，每个含 category/description/durationMinutes- withDemo=true 时额外生成最近 7 天的演示预约（给后台图表有数据看）门店图片用 unsplash 外链（auto=format&fit=crop&w=600&q=80），发型师头像用 unsplash 人像外链（auto=format&fit=crop&w=200&q=80）。```---### 阶段 5：管理后台框架```用 Vue 3 + Vite 创建管理后台，文件结构如下：src/├── api.js        # axios 实例，baseURL 从 import.meta.env.VITE_API_BASE 读取（空时走 /api 由 vite proxy 转发），自动附带 localStorage 里的 admin_token，401 自动跳 #/login├── router.js     # createWebHashHistory，路由：/login → Login，/ → Layout（子路由：/dashboard, /stores, /barbers, /appointments, /services）├── style.css     # 全局暖色设计令牌（--primary: #c98d58），button:not(.link-button) 设默认样式，.link-button 透明无背景└── main.js设计风格：- 页面背景：米色暖色调（#fffaf5 → #f4ebe1 渐变）- 侧边栏：深色（#151c24 → #0f1720），宽 210px，含[[品牌]] logo 和 SVG 图标导航- 卡片：白色半透明，带暖色阴影- 按钮：棕金色（#c98d58）同时生成 .env.production（VITE_API_BASE=云托管公网域名）和 vercel.json。```---### 阶段 6：管理后台各页面```实现管理后台的 5 个视图：1. Dashboard.vue   - 顶部 5 张统计卡：门店总数/发型师总数/今日预约/近30天预约/近30天营业额   - 2 个图表（ECharts）：预约趋势折线图（近7天）/ 营业额柱状图（近7天）   - 1 个饼图：预约状态占比（已预约/已完成/已取消）   - 门店排行表：门店名/今日/近30天/近30天金额   - 数据来自 GET /api/admin/stats2. Stores.vue — 门店增删改查，表格列：名称/行政区/地址/电话/营业时间/发型师数/状态3. Barbers.vue — 发型师管理   - 表单字段：所属门店/姓名/职级(select)/职位称谓/评分/评价数/擅长(多选 chip)/简介   - 头像上传：隐藏文件输入框，上传后用版本号（Date.now()）做 query 参数防缓存   - 头像 URL 构造：${import.meta.env.VITE_API_BASE || ''}/api/barbers/${id}/avatar?v=${version}4. Services.vue — 服务项目管理，字段：名称/分类/价格/时长/状态/说明5. Appointments.vue   - 筛选栏：门店/发型师/日期/状态   - 表格：预约号/时间/客户/门店/发型师/项目/金额/状态/操作   - 操作列：「完成」橙色小按钮、「取消」灰色小按钮（scoped 样式，不受全局污染）```---### 阶段 7：小程序框架```创建微信小程序项目（原生，非 uni-app），配置文件如下：app.json:- pages: index/stores/store-detail/stylists/stylist-detail/services/confirm/success/appointments- tabBar 3 项：首页(pages/index/index) / 门店(pages/stores/index) / 预约(pages/appointments/index)- 导航栏背景 #fffaf4，文字 blackapp.wxss 设计基调（haircodex 暖色风）：- page 背景 #fffaf4，字色 #241812- .card: 白色背景，暖色边框 #f0e1d2，圆角 18rpx，暖色阴影- .button-primary: 棕金渐变（#d8a16d → #bc7a42），高 88rpx，圆角 44rpx- .tag: 暖色标签，背景 #fff2e6，字色 #a76535- image 全局加 background-color: #f3e7d8（占位底色）config.js 导出：cloudEnv（云托管环境ID）、cloudService（服务名）、appidapp.js: onLaunch 里调用 wx.cloud.init({ env: cloudEnv })```---### 阶段 8：小程序工具函数```实现两个 utils：utils/api.js- 导出 request(path, method='GET', data) 函数- 使用 wx.cloud.callContainer 调用云托管- path 自动加 /api/m 前缀- header 必须包含 'X-WX-SERVICE': cloudService- GET 请求失败时自动重试最多 3 次，递增退避（800ms、1600ms）- POST/DELETE 等写操作不重试（避免重复下单）- 业务错误（有 res.data.error）不重试，直接 rejectutils/booking.js- getBookingDraft() / setBookingDraft(partial) / clearBookingDraft()  - 存储 key: 'tina_booking_draft'，内含 storeId/stylistId/serviceId/appointmentDate/timeSlot- getCustomer() / setCustomer(info)  - 存储 key: 'tina_customer'，内含 customerName/customerPhone  - 独立于 bookingDraft，下单成功后保留，下次自动回填- nextFiveDays()  - 返回未来5天数组：[{value:'2026-06-14', label:'今天', short:'06.14'}, ...]```---### 阶段 9：小程序核心页面```实现以下小程序页面（原生 WXML + JS，haircodex 暖色风格）：1. stylists/index（发型师+时间选择合并页）：   - 顶部 tab 过滤（全部/剪发/染发/烫发/造型）   - 发型师卡片列表：头像（圆形）/姓名/职级/评分/擅长，点击选中高亮（打勾圆圈）   - 选中发型师后，下方展开日期选择（5天横向网格）+ 时段网格（4列）   - 底部固定 footer 栏显示已选日期时间，「下一步」按钮   - JS 逻辑：选发型师 → setBookingDraft({stylistId, storeId}) → loadSlots()；选日期/时段 → setBookingDraft({appointmentDate, timeSlot})2. confirm/index（确认下单页）：   - 顶部汇总卡片（门店名/发型师/服务/时间）   - 表单：姓名输入框、手机号输入框、备注 textarea   - 全部用 model:value 双向绑定（不要 value+bindinput，真机受控输入有回写问题）   - 输入框固定高度 88rpx，line-height 88rpx   - 底部固定 footer：金额 + 确认预约按钮   - onLoad 时从 getCustomer() 自动回填姓名手机号   - submit 时校验手机号格式，成功后 setCustomer() 保存供下次回填3. appointments/index（我的预约页）：   - 顶部搜索框（model:value 绑定手机号，高度 72rpx）+ 查询按钮   - Tab 过滤：全部/待服务/已完成/已取消   - 预约卡片：门店名/状态/发型师头像+姓名/服务名/日期时间   - onShow 时自动从 getCustomer().customerPhone 带出手机号并查询```---### 阶段 10：部署配置```为项目添加部署配置：1. server/Dockerfile：   - 基于 node:20-alpine   - 只安装生产依赖（npm ci --omit=dev）   - ENV NODE_ENV=production PORT=80   - EXPOSE 80   - CMD ["node", "src/server.js"]2. server/.dockerignore：排除 node_modules/.env/tests/*.log3. 微信云托管说明：   - 代码包只传 server/ 目录（含 Dockerfile）   - 端口填 80   - 最小实例数设为 1（避免冷启动）   - 环境变量：NODE_ENV/DATABASE_URL/JWT_SECRET/OTP_MODE/OTP_FIXED_CODE/ADMIN_USERNAME/ADMIN_PASSWORD4. Vercel 部署：   - admin-web/vercel.json: {"framework":"vite","buildCommand":"npm run build","outputDirectory":"dist"}   - admin-web/.env.production: VITE_API_BASE=https://你的云托管域名   - 部署命令：npx vercel --prod --scope 账号名```---## 八、开发时踩过的坑（重要）以下是本项目实际开发中遇到的非显而易见的问题，提示词里最好提前说明，避免 AI 绕弯路：| 坑 | 现象 | 解法 ||---|---|---|| 微信真机受控输入 | `value+bindinput` 模式真机上打字显示在第二行/不显示 | 改用 `model:value` 双向绑定 || 输入框文字跑框外 | 真机上输入框没固定高度，文字溢出 | `height: 88rpx; line-height: 88rpx; padding: 0 22rpx` || 头像真机裂图 | 图片 src 是云托管测试域名，加不进 downloadFile 白名单 | 后端返回 `data:image/...;base64,...` 内联地址 || Supabase pooler 熔断 | 容器密码错误反复重启撞库，触发熔断封锁 | 停掉崩溃的容器版本，等约 10 分钟，换正确密码重新部署 || Vercel 生产环境头像裂图 | 管理后台用相对路径 `/api/barbers/...`，Vercel 上无 proxy | 用 `import.meta.env.VITE_API_BASE` 拼绝对路径 || CSS 全局污染 link-button | 全局 `button:hover` 给「删除」按钮加了背景色块 | 改 `button:not(.link-button)` 排除链接式按钮 || 云托管冷启动 | 空闲时容器缩到 0，第一个请求超时 | 最小实例数设 1；接口层 GET 加自动重试 || callContainer 超时误判 | 灰度基础库 3.16.1 有 bug，报 timeout 但接口实际通 | 开发者工具切到稳定版基础库 || pg-mem 和真实 PG 行为差异 | 某些 SQL 在 pg-mem 里跑通但真实 PG 报错 | 关键 SQL 语法参考真实 PG 文档，避免 pg-mem 特有宽松 |

```

## 一、项目背景与目标
**业务场景**：连锁美发店（5 家门店、20 位发型师）的线上预约系统，替代电话/微信手动排班。
**三端产品**：
| 端 | 用户 | 核心动作 |
|---|---|---|
| 微信小程序 | 顾客 | 选门店 → 选发型师+时间 → 选项目 → 填姓名手机号 → 下单 |
| 管理后台（Web） | 店长/运营 | 管门店、管发型师（含头像）、管服务项目、查看/处理预约 |
| 后端 API | 两端调用 | 数据持久化、业务逻辑、鉴权 |
**核心约束**：
- 小程序是**个人主体**，不能使用需要企业资质的服务
- 顾客**免微信登录**，填手机号下单即可
- 头像在真机免域名白名单显示

---

## 二、技术栈选型

### 后端：Node.js + Express + PostgreSQL
```
server/
├── src/
│   ├── app.js        # 路由注册（/api/admin/* 和 /api/m/*）
│   ├── db.js         # 数据库连接（pg-mem 内存库 / 真实 PG 自动切换）
│   ├── repo.js       # 数据访问层（Stores/Barbers/Appointments/Services）
│   ├── schema.sql    # 建表 DDL
│   ├── seed.js       # 初始化数据
│   ├── auth.js       # JWT 鉴权（管理员 + 顾客两套）
│   ├── services.js   # 价目表（现已改为数据库表）
│   └── slots.js      # 时段计算
└── Dockerfile        # 云托管容器镜像
```
**选型理由**：
- Express 轻量，适合中小规模 API
- PostgreSQL 支持唯一索引防重复预约（核心业务约束）
- `db.js` 双模式设计：无 `DATABASE_URL` 时启动 pg-mem 内存库，开发零配置；有时连真实 PG，一行切换

### 管理后台：Vue 3 + Vite + ECharts
```
admin-web/
├── src/
│   ├── api.js           # axios 封装（自动带 token，401 踢回登录）
│   ├── router.js        # Hash 路由（无需服务器重写配置）
│   ├── style.css        # 全局暖色设计令牌
│   └── views/
│       ├── Dashboard.vue  # 5 统计卡 + 3 图表 + 门店排行
│       ├── Stores.vue     # 门店 CRUD
│       ├── Barbers.vue    # 发型师 CRUD + 头像上传
│       ├── Services.vue   # 服务项目 CRUD
│       └── Appointments.vue # 预约查看/处理
├── .env.production      # VITE_API_BASE=云托管公网域名
└── vercel.json          # Vercel 部署配置
```
**选型理由**：
- Vue 3 + Vite 开发体验好，构建快
- Hash 路由部署到 Vercel 免重写配置
- ECharts 图表成熟，已有依赖

### 小程序：微信原生（WXML + JS）
```
miniprogram/
├── app.js               # wx.cloud.init 初始化
├── config.js            # cloudEnv + cloudService 配置
├── utils/
│   ├── api.js           # wx.cloud.callContainer 封装（GET 自动重试）
│   └── booking.js       # 下单草稿 + 顾客信息持久化
└── pages/
├── index/           # 首页（hero + 快捷入口 + 附近门店）
├── stores/          # 门店列表
├── store-detail/    # 门店详情（含发型师头像列表）
├── stylists/        # 发型师列表 + 日期时段（合并页）
├── stylist-detail/  # 发型师详情 + 作品集
├── services/        # 选服务项目
├── confirm/         # 填姓名手机号确认
├── success/         # 预约成功
└── appointments/    # 我的预约（手机号查询）
```
**选型理由**：
- 个人主体小程序，`wx.cloud.callContainer` 走微信内部通道，**免服务器域名备案**
- 原生框架无额外构建配置，小程序审核更稳定

### 部署架构
```
顾客手机（微信小程序）
│  wx.cloud.callContainer（内部通道）
▼
微信云托管（Node.js 容器，端口 80）
│  DATABASE_URL
▼
Supabase PostgreSQL（云数据库，免费档）
店长浏览器
│  HTTPS
▼
Vercel（admin-web 静态托管，免费）
│  VITE_API_BASE（云托管公网域名）
▼
微信云托管（同一个后端）
```
---

## 三、数据库设计

### 核心表
```sql
-- 门店
stores(id, name, address, phone, open_hour, close_hour,
district, image_url, rating, distance_km)
-- 发型师
barbers(id, store_id, name, title, bio, active,
level, rating, review_count, specialties, works, avatar_url)
-- 发型师头像（单独表，存 base64）
barber_avatars(barber_id, content_type, data_base64, updated_at)
-- 服务项目
services(id, name, category, description, price,
duration_minutes, status)
-- 顾客
customers(id, openid, phone, name)
-- 预约
appointments(id, store_id, barber_id, customer_id,
date, slot, service, amount, status, note)
-- 防重复：同一发型师+日期+时段只能有一条 booked 状态预约
CREATE UNIQUE INDEX uniq_barber_slot_booked
ON appointments(barber_id, date, slot)
WHERE status = 'booked';
```

### 关键设计决策
- **时段**用整点 `INTEGER`（10 = 10:00），API 层与 `HH:00` 字符串互转
- **头像**以 base64 存库，接口返回 `data:image/png;base64,...` 内联地址，微信 `<image>` 免白名单直接显示
- **服务项目**从代码内固定数组改为数据库表，支持后台增删改

---

## 四、接口设计

### 两套接口前缀隔离
| 前缀 | 调用方 | 鉴权 |
|---|---|---|
| `/api/m/*` | 微信小程序 | 免登录（手机号即身份） |
| `/api/admin/*` | 管理后台 | JWT（管理员账号密码） |

### 小程序核心接口
```
GET  /api/m/stores                          # 门店列表
GET  /api/m/stores/:id                      # 门店详情
GET  /api/m/stylists?storeId=&category=     # 发型师列表
GET  /api/m/stylists/:id                    # 发型师详情（含 base64 头像）
GET  /api/m/services?category=              # 服务项目
GET  /api/m/appointments/slots?stylistId=&date=  # 可约时段
POST /api/m/appointments                    # 下单（手机号下单，免登录）
GET  /api/m/appointments?phone=             # 查我的预约
```

### 管理后台核心接口
```
POST /api/admin/login                       # 管理员登录
GET  /api/admin/stats                       # 概览统计
GET/POST/PUT/DELETE /api/admin/stores       # 门店 CRUD
GET/POST/PUT/DELETE /api/admin/barbers      # 发型师 CRUD
PUT /api/admin/barbers/:id/avatar           # 上传头像（二进制）
GET/POST/PUT/DELETE /api/admin/services     # 服务项目 CRUD
GET /api/admin/appointments                 # 预约查询（多条件筛选）
POST /api/admin/appointments/:id/status     # 标记完成/取消
```
---

## 五、小程序预约流程
```
首页
└─> 门店列表 ──> 门店详情
└─> 发型师列表（含日期+时段选择，合并页）
└─> 发型师详情（可查作品集）
└─> 选服务项目
└─> 确认页（填姓名手机号，自动回填上次）
└─> 预约成功页
我的预约（手机号查询，Tab）
```
**关键体验设计**：
- 发型师选择和时间选择**合并为一页**（选完发型师直接展开日期/时段）
- 顾客姓名手机号存独立持久化 key，**只填一次**，后续自动回填
- GET 接口失败**自动重试 3 次**（递增退避），应对云托管冷启动

---

## 六、部署要点

### 微信云托管（后端）
**环境变量**：
```
NODE_ENV=production
DATABASE_URL=postgresql://用户:密码@主机:6543/postgres
JWT_SECRET=（32位以上随机字符串）
OTP_MODE=fixed
OTP_FIXED_CODE=123456
ADMIN_USERNAME=admin
ADMIN_PASSWORD=（强密码）
```
**注意事项**：
- 端口填 **80**（Dockerfile 已设置）
- 代码包只传 `server/` 目录（含 Dockerfile）
- 最小实例数设为 **1**（避免冷启动）
- `DATABASE_URL` 推荐用 Supabase **Transaction pooler**（端口 6543），不用直连

### Vercel（管理后台）
```bash
cd admin-web
npx vercel --prod --scope 你的账号名
```
`vercel.json` 已配置 framework/buildCommand/outputDirectory，部署时自动读取 `.env.production` 的 `VITE_API_BASE`。

### 小程序发布
- `callContainer` 免服务器域名备案，**不需要配置 request 合法域名**
- 门店图用外链（如 unsplash），需在「downloadFile 合法域名」加对应域名
- 审核类目：**生活服务 → 美容/美发**

---

## 七、从零复现的 AI 提示词模板
以下提示词按开发顺序排列，每条均可直接粘贴给 AI 编程工具（Claude Code / Cursor 等）使用。
---

### 阶段 1：初始化后端
```
帮我创建一个 Node.js + Express 后端项目，用于美发预约系统。
技术要求：
- ESM 模块（package.json 里 "type": "module"）
- 端口从环境变量 PORT 读取，默认 4000
- 支持两种数据库模式：
- 有 DATABASE_URL 时连接真实 PostgreSQL（需配 SSL）
- 没有时用 pg-mem 内存库（开发零配置）
- 启动时自动执行 schema.sql 建表
- 项目结构：src/server.js, src/app.js, src/db.js, src/schema.sql

数据库表：
1. stores(id BIGSERIAL, name, address, phone, open_hour, close_hour, district, image_url, rating, distance_km)
2. barbers(id BIGSERIAL, store_id FK, name, title, bio, active, level, rating, review_count, specialties TEXT, works TEXT, avatar_url)
3. barber_avatars(barber_id PK FK, content_type, data_base64, updated_at)
4. services(id BIGSERIAL, name, category, description, price, duration_minutes, status)
5. customers(id BIGSERIAL, openid UNIQUE, phone UNIQUE, name)
6. appointments(id BIGSERIAL, store_id FK, barber_id FK, customer_id FK, date TEXT, slot INTEGER, service TEXT, amount INTEGER, status TEXT DEFAULT 'booked', note TEXT)
7. 唯一索引：appointments(barber_id, date, slot) WHERE status = 'booked'
生成 src/schema.sql 和 src/db.js（含 connectDB / query / queryOne 三个导出函数）。
```
---

### 阶段 2：数据访问层
```
在 src/repo.js 里实现数据访问层，导出以下对象：
Stores: { all, byId, create, update, remove }
Barbers: { byStoreActive, byId, list, create, update, remove }
- 查询时 LEFT JOIN barber_avatars，暴露 hasAvatar 和 avatarUpdatedAt
- mapBarber 输出同时包含 _id（兼容旧版）和 id（新版）
- specialties/works 是逗号分隔字符串，mapBarber 时解析为数组

Services: { all, activeAll, byId, byName, create, update, remove }
Customers: { ensure(phone), ensureByOpenid(openid), setName }
Appointments: { create, byId, mine(customerId), byPhone(phone), setStatus, takenSlots, search }
Avatars: { get(barberId), set(barberId, contentType, base64) }
Stats: { summary, countByDate, rangeSummary, storeRanking, statusCounts, dailyTrend }
所有 map 函数统一做 camelCase 映射。
```
---

### 阶段 3：API 路由
```
在 src/app.js 里注册所有路由，分两个命名空间：
【/api/m/* 小程序端，免登录】
- GET /api/m/stores — 门店列表
- GET /api/m/stores/:id — 门店详情
- GET /api/m/stylists — 发型师列表（支持 storeId/category 过滤）
- 已上传头像的发型师，avatarUrl 从库里取 base64 拼成 data:image 内联地址
- GET /api/m/stylists/:id — 发型师详情（同上处理头像）
- GET /api/m/services — 服务项目（支持 category 过滤）
- GET /api/m/appointments/slots?stylistId&date — 可约时段（返回 ["10:00","11:00"...] 字符串数组）
- POST /api/m/appointments — 手机号下单（校验手机号格式；service 用 Services.byId 查价格；唯一索引冲突返回 409）
- GET /api/m/appointments?phone= — 按手机号查预约

时段说明：库里存整点 INTEGER，对外用 "HH:00" 字符串互转。
状态说明：库里存 'booked'，对外翻译为 'pending'。
【/api/admin/* 管理后台，需 JWT】
- POST /api/admin/login — 账号密码登录
- GET /api/admin/stats — 概览（todayAppointments/monthAppointments/monthRevenue/storeRanking/trend）
- 门店 CRUD: GET/POST/PUT/DELETE /api/admin/stores
- 发型师 CRUD: GET/POST/PUT/DELETE /api/admin/barbers（specialties/works 前端传数组，库存逗号分隔）
- PUT /api/admin/barbers/:id/avatar — 上传头像（用 express.raw 接收二进制，存 base64 到 barber_avatars）
- 服务项目 CRUD: GET/POST/PUT/DELETE /api/admin/services
- GET /api/admin/appointments — 多条件查询（storeId/barberId/date/status）
- POST /api/admin/appointments/:id/status — 更新状态

```
---

### 阶段 4：Seed 数据
```
在 src/seed.js 里写初始化函数 ensureSeed({ force, withDemo })：
- force=true 时清空所有表重新灌
- 空库时自动灌：5 家北京门店（含 imageUrl/district/rating），每店 4 位发型师（含 avatarUrl/specialties/level/rating）
- 初始服务项目：剪发¥58/洗剪吹¥88/护理¥168/烫发¥298/染发¥328，每个含 category/description/durationMinutes
- withDemo=true 时额外生成最近 7 天的演示预约（给后台图表有数据看）

门店图片用 unsplash 外链（auto=format&fit=crop&w=600&q=80），
发型师头像用 unsplash 人像外链（auto=format&fit=crop&w=200&q=80）。
```
---

### 阶段 5：管理后台框架
```
用 Vue 3 + Vite 创建管理后台，文件结构如下：
src/
├── api.js        # axios 实例，baseURL 从 import.meta.env.VITE_API_BASE 读取（空时走 /api 由 vite proxy 转发），自动附带 localStorage 里的 admin_token，401 自动跳 #/login
├── router.js     # createWebHashHistory，路由：/login → Login，/ → Layout（子路由：/dashboard, /stores, /barbers, /appointments, /services）
├── style.css     # 全局暖色设计令牌（--primary: #c98d58），button:not(.link-button) 设默认样式，.link-button 透明无背景
└── main.js
设计风格：
- 页面背景：米色暖色调（#fffaf5 → #f4ebe1 渐变）
- 侧边栏：深色（#151c24 → #0f1720），宽 210px，含品牌 logo 和 SVG 图标导航
- 卡片：白色半透明，带暖色阴影
- 按钮：棕金色（#c98d58）

同时生成 .env.production（VITE_API_BASE=云托管公网域名）和 vercel.json。
```
---

### 阶段 6：管理后台各页面
```
实现管理后台的 5 个视图：
1. Dashboard.vue
- 顶部 5 张统计卡：门店总数/发型师总数/今日预约/近30天预约/近30天营业额
- 2 个图表（ECharts）：预约趋势折线图（近7天）/ 营业额柱状图（近7天）
- 1 个饼图：预约状态占比（已预约/已完成/已取消）
- 门店排行表：门店名/今日/近30天/近30天金额
- 数据来自 GET /api/admin/stats

2. Stores.vue — 门店增删改查，表格列：名称/行政区/地址/电话/营业时间/发型师数/状态
3. Barbers.vue — 发型师管理
- 表单字段：所属门店/姓名/职级(select)/职位称谓/评分/评价数/擅长(多选 chip)/简介
- 头像上传：隐藏文件输入框，上传后用版本号（Date.now()）做 query 参数防缓存
- 头像 URL 构造：${import.meta.env.VITE_API_BASE || ''}/api/barbers/${id}/avatar?v=${version}

4. Services.vue — 服务项目管理，字段：名称/分类/价格/时长/状态/说明
5. Appointments.vue
- 筛选栏：门店/发型师/日期/状态
- 表格：预约号/时间/客户/门店/发型师/项目/金额/状态/操作
- 操作列：「完成」橙色小按钮、「取消」灰色小按钮（scoped 样式，不受全局污染）

```
---

### 阶段 7：小程序框架
```
创建微信小程序项目（原生，非 uni-app），配置文件如下：
app.json:
- pages: index/stores/store-detail/stylists/stylist-detail/services/confirm/success/appointments
- tabBar 3 项：首页(pages/index/index) / 门店(pages/stores/index) / 预约(pages/appointments/index)
- 导航栏背景 #fffaf4，文字 black

app.wxss 设计基调（haircodex 暖色风）：
- page 背景 #fffaf4，字色 #241812
- .card: 白色背景，暖色边框 #f0e1d2，圆角 18rpx，暖色阴影
- .button-primary: 棕金渐变（#d8a16d → #bc7a42），高 88rpx，圆角 44rpx
- .tag: 暖色标签，背景 #fff2e6，字色 #a76535
- image 全局加 background-color: #f3e7d8（占位底色）

config.js 导出：cloudEnv（云托管环境ID）、cloudService（服务名）、appid
app.js: onLaunch 里调用 wx.cloud.init({ env: cloudEnv })
```
---

### 阶段 8：小程序工具函数
```
实现两个 utils：
utils/api.js
- 导出 request(path, method='GET', data) 函数
- 使用 wx.cloud.callContainer 调用云托管
- path 自动加 /api/m 前缀
- header 必须包含 'X-WX-SERVICE': cloudService
- GET 请求失败时自动重试最多 3 次，递增退避（800ms、1600ms）
- POST/DELETE 等写操作不重试（避免重复下单）
- 业务错误（有 res.data.error）不重试，直接 reject

utils/booking.js
- getBookingDraft() / setBookingDraft(partial) / clearBookingDraft()
- 存储 key: 'tina_booking_draft'，内含 storeId/stylistId/serviceId/appointmentDate/timeSlot
- getCustomer() / setCustomer(info)
- 存储 key: 'tina_customer'，内含 customerName/customerPhone
- 独立于 bookingDraft，下单成功后保留，下次自动回填
- nextFiveDays()
- 返回未来5天数组：[{value:'2026-06-14', label:'今天', short:'06.14'}, ...]

```
---

### 阶段 9：小程序核心页面
```
实现以下小程序页面（原生 WXML + JS，haircodex 暖色风格）：
1. stylists/index（发型师+时间选择合并页）：
- 顶部 tab 过滤（全部/剪发/染发/烫发/造型）
- 发型师卡片列表：头像（圆形）/姓名/职级/评分/擅长，点击选中高亮（打勾圆圈）
- 选中发型师后，下方展开日期选择（5天横向网格）+ 时段网格（4列）
- 底部固定 footer 栏显示已选日期时间，「下一步」按钮
- JS 逻辑：选发型师 → setBookingDraft({stylistId, storeId}) → loadSlots()；选日期/时段 → setBookingDraft({appointmentDate, timeSlot})

2. confirm/index（确认下单页）：
- 顶部汇总卡片（门店名/发型师/服务/时间）
- 表单：姓名输入框、手机号输入框、备注 textarea
- 全部用 model:value 双向绑定（不要 value+bindinput，真机受控输入有回写问题）
- 输入框固定高度 88rpx，line-height 88rpx
- 底部固定 footer：金额 + 确认预约按钮
- onLoad 时从 getCustomer() 自动回填姓名手机号
- submit 时校验手机号格式，成功后 setCustomer() 保存供下次回填

3. appointments/index（我的预约页）：
- 顶部搜索框（model:value 绑定手机号，高度 72rpx）+ 查询按钮
- Tab 过滤：全部/待服务/已完成/已取消
- 预约卡片：门店名/状态/发型师头像+姓名/服务名/日期时间
- onShow 时自动从 getCustomer().customerPhone 带出手机号并查询

```
---

### 阶段 10：部署配置
```
为项目添加部署配置：
1. server/Dockerfile：
- 基于 node:20-alpine
- 只安装生产依赖（npm ci --omit=dev）
- ENV NODE_ENV=production PORT=80
- EXPOSE 80
- CMD ["node", "src/server.js"]

2. server/.dockerignore：排除 node_modules/.env/tests/*.log
3. 微信云托管说明：
- 代码包只传 server/ 目录（含 Dockerfile）
- 端口填 80
- 最小实例数设为 1（避免冷启动）
- 环境变量：NODE_ENV/DATABASE_URL/JWT_SECRET/OTP_MODE/OTP_FIXED_CODE/ADMIN_USERNAME/ADMIN_PASSWORD

4. Vercel 部署：
- admin-web/vercel.json: {"framework":"vite","buildCommand":"npm run build","outputDirectory":"dist"}
- admin-web/.env.production: VITE_API_BASE=https://你的云托管域名
- 部署命令：npx vercel --prod --scope 账号名

```
---

## 八、开发时踩过的坑（重要）
以下是本项目实际开发中遇到的非显而易见的问题，提示词里最好提前说明，避免 AI 绕弯路：
| 坑 | 现象 | 解法 |
|---|---|---|
| 微信真机受控输入 | `value+bindinput` 模式真机上打字显示在第二行/不显示 | 改用 `model:value` 双向绑定 |
| 输入框文字跑框外 | 真机上输入框没固定高度，文字溢出 | `height: 88rpx; line-height: 88rpx; padding: 0 22rpx` |
| 头像真机裂图 | 图片 src 是云托管测试域名，加不进 downloadFile 白名单 | 后端返回 `data:image/...;base64,...` 内联地址 |
| Supabase pooler 熔断 | 容器密码错误反复重启撞库，触发熔断封锁 | 停掉崩溃的容器版本，等约 10 分钟，换正确密码重新部署 |
| Vercel 生产环境头像裂图 | 管理后台用相对路径 `/api/barbers/...`，Vercel 上无 proxy | 用 `import.meta.env.VITE_API_BASE` 拼绝对路径 |
| CSS 全局污染 link-button | 全局 `button:hover` 给「删除」按钮加了背景色块 | 改 `button:not(.link-button)` 排除链接式按钮 |
| 云托管冷启动 | 空闲时容器缩到 0，第一个请求超时 | 最小实例数设 1；接口层 GET 加自动重试 |
| callContainer 超时误判 | 灰度基础库 3.16.1 有 bug，报 timeout 但接口实际通 | 开发者工具切到稳定版基础库 |
| pg-mem 和真实 PG 行为差异 | 某些 SQL 在 pg-mem 里跑通但真实 PG 报错 | 关键 SQL 语法参考真实 PG 文档，避免 pg-mem 特有宽松 |
```

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/10.png)

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/11.png)

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/12.png)

本地开发完成后，在微信开发者工具里测试小程序前端页面。

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/13.png)

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/14.png)

- 跟据ClaudeCode给你的后台地址，测试后台功能。

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/15.png)

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/16.png)

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/17.png)

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/18.png)

### 如何部署到云数据库上

### 本地测试没问题后，输入提示词：

我要把小程序部署到云端。

会让你选择云数据库，例如腾讯云、supabase等。

supabase免费可以先用这个，因为supabase服务器在海外，如果用户量大或者感觉延迟太大，再选付费的腾讯云数据库。

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/19.png)

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/20.png)

新建项目后，在supabase搜索Connect to your project，选择direct

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/21.png)

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/22.png)

把上图的connection string发给claudecode。

### 数据库已经验证通过，接下来到微信云托管把后端部署上去

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/23.png)

### 微信云托管

https://cloud.weixin.qq.com/

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/24.png)

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/25.png)

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/26.png)

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/27.png)

### 部署完成：

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/28.png)

### 查看运行日志：

构建成功、镜像推送成功、服务已部署!这一步过了。 但构建成功 ≠ 容器跑起来了，现在要确认两件事: 1. 看「运行日志」(不是构建日志) 构建日志只说明镜像造好了。切到这个服务的运行日志,看容器启动后有没有打印: ✅ 已连接 PostgreSQL 。

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/29.png)

后端正式在线了，其中「跳过 seed」是对的，它检测到 Supabase 里已经有数据(我们本地验证时灌的),所以不重复灌,数据都在。

目标是把美发预约小程序发布上线。后端已成功部署到微信云托管、连上 Supabase

数据库并运行正常。下一步，把公网访问域名发给claudecode,它会修改 config.js 接上小程序。

### 下一步：接上小程序

找到公网访问域名

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/30.png)

公网域名发给claudecode让它去配置。

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/31.png)

在微信云托管中获取环境ID，发给claudecode。

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/32.png)

查看微信开发者工具中 ，小程序是否正常，预约流程门店显示等。

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/33.png)

注：有时会出现重新打开微信开发者工具，门店不显示的情况，点击重新编译按钮即可正常显示。原因如下：

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/34.png)

### 解决方法：把最小实例数改成1，如下图：实例副本数最小值改为1

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/35.png)

保存后，会自动重新部署。

开发者工具点「编译」→ 门店等信息就直接秒出,不用像之前那样多点几次了。

接下来：真机预览、图片搬云存储、管理后台上线、正式发布提交审核

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/36.png)

### 用手机扫码，即可看到真机预览如下

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/37.jpg)

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/38.png)

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/39.png)

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/40.png)

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/41.png)

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/42.png)

### 接下来去微信云托管中，重新部署后端

- 点击发布-》手动上传代码包-》上传新的代码zip文件-》发布。

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/43.png)

接下来把管理后台部署到vercel云上。

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/44.png)

网页登陆vercel后会自动跳出授权页面，点击allow授权，claudecode即可使用vercel CLI自动部署。

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/45.png)

### 管理后台地址：

https://admin-web-roan-eight.vercel.app/#/dashboard

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/46.png)

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/47.png)

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/48.png)

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/49.png)

微信开发者工具-》点击编译-》点击预览  手机扫二维码真机预览

刚才在管理后台 https://admin-web-roan-eight.vercel.app/修改的理发师头像，可以在真机预览看到了。

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/50.jpg)

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/51.png)

### 微信开发者工具：右上角点击上传

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/52.png)

最后一步：备案和提交上线。

如果要正式上线小程序，需要在小程序后台点击【备案】，备案通过后，点击【提交审核】

![5-15 如何用ClaudeCode开发微信小程序 配图](/kb-media/qianshao5/5-15/53.png)

---

## 反向链接

> 以下页面正向链接到本页（双向链接的另一半）。

- **AI小课**：[[5-14 如何用Codex开发APP]], [[5-16 如何用AI做歌曲翻唱：改变曲风和音色]]