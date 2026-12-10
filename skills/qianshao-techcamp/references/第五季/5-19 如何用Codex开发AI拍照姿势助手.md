# 5-19 如何用Codex开发AI拍照姿势助手

> 来源：前哨科技特训营（王煜全）· AI 小课要点 + 逐字稿提取。

## 本目录相邻

- 上一篇：[[5-18 如何从零搭建AI Agent智能体]]
- 下一篇：[[5-2 OpenClaw本地部署：打造你的AI数字员工]]

## 全文


> 系列：前哨AI小课 · 第五季（共 26 讲）
> 讲次：5-19 · 直播日期：2026-07-12
> 来源：前哨科技特训营 · AI小课（讲师 & 制作人 Tina，创新地图 VP）
> 索引：[[前哨AI小课第五季]]
> 整理：由《2026.8.30-【前哨AI小课】第五季要点总结.docx》转换，图文均来自原稿

---

## 【主要内容】

### 如何更新Codex和设置GPT5.6模型

### 实操案例：用Codex开发拍照姿势助手

## 三、应用上线：如何部署到云服务器上

## 【直播/回放地址】

https://apps2x1w9ld7667.h5.xet.pomoho.com/v4/course/alive/l_6a4e036de4b0694c5be5f5f4?app_id=apps2X1w9ld7667&alive_mode=0&pro_id=p_69a525f9e4b0694c5b905323&type=2

## 【课前准备】

- 科学上网
- 学完第13节课

### TinaPose-AI拍照姿势助手

### 体验地址：

https://tinapose.vercel.app/

![5-19 如何用Codex开发AI拍照姿势助手 配图](/kb-media/qianshao5/5-19/01.png)

## 一、如何更新Codex和设置GPT5.6模型

美东时间7月9日，OpenAI发布了GPT5.6，

### 要使用最新模型，需要更新Codex

- CLI客户端，

### 在终端/cmd/powershell中运行如下命令

npm update -g @openai/codex

```
npm update -g @openai/codex
```

![5-19 如何用Codex开发AI拍照姿势助手 配图](/kb-media/qianshao5/5-19/02.png)

### 桌面客户端：

点击 用户名右下角的【更新】，

### 更新后点击模型就可以看到GPT5.6模型

![5-19 如何用Codex开发AI拍照姿势助手 配图](/kb-media/qianshao5/5-19/03.png)

![5-19 如何用Codex开发AI拍照姿势助手 配图](/kb-media/qianshao5/5-19/04.png)

- Sol：旗舰、能力最强
- Terra：更低成本的强力选择
- Luna：速度最快、性价比最高

API 价格也直接反映了这个层级：

| 模型 | 输入 / 100万 tokens | 输出 / 100万 tokens |
| --- | --- | --- |
| Sol | 5 美元 | 30 美元 |
| Terra | 2.5 美元 | 15 美元 |
| Luna | 1 美元 | 6 美元 |

## 二、实操案例：用Codex开发拍照姿势助手

### TinaPose-AI拍照姿势助手

### 体验地址：

- https://tinapose.vercel.app/

![5-19 如何用Codex开发AI拍照姿势助手 配图](/kb-media/qianshao5/5-19/05.png)

![5-19 如何用Codex开发AI拍照姿势助手 配图](/kb-media/qianshao5/5-19/06.png)

### TinaPose原理：

可以把 TinaPose 想成一个“先写拍照动作说明书，再画出示范图”的工具。

### 整体流程

- 用户上传一张空场景照片，例如咖啡馆、街道、海边。
- 前端读取图片的宽高，并让用户选择姿势模板，例如站姿、坐姿、回头、伸展。
- 图片、尺寸、模板一起发到 /api/generate-pose。
- 后端先生成 PoseGuide，再决定用 OpenAI 生图，还是用本地 SVG/Canvas 兜底。
- 页面显示“背景照片 + 半透明模特参考”，用户可下载 PNG。

![5-19 如何用Codex开发AI拍照姿势助手 配图](/kb-media/qianshao5/5-19/07.png)

![5-19 如何用Codex开发AI拍照姿势助手 配图](/kb-media/qianshao5/5-19/08.png)

### 初始提示词：

请在【pose】文件夹开发【TinaPose】项目。技术栈使用 Next.js App Router、TypeScript、Tailwind CSS、shadcn/ui 风格组件、lucide-react、Vitest。产品是拍照姿势助手：用户上传 JPG/PNG 背景图，最大 10MB，选择姿势模板，生成白色半透明模特参考图和中文拍摄指导，支持下载 PNG。页面：1. 首页 `/`：深色背景，固定顶部导航。模块为 Hero、生成器展示、案例、使用指南、适用场景、FAQ、CTA、Footer。导航包含：生成器、案例、使用指南、FAQ。不要价格区，不要核心功能区。案例标题为“不同场景案例”。首页图片保持原比例，不裁切。2. 生成器 `/generator`：左侧上传和模板选择，中间预览与半透明模特，右侧中文指导。不要“姿势线稿”模式，不要 render mode 切换，一律用半透明模特。3. API：`POST /api/generate-pose`，接收 multipart/form-data：image、width、height、poseTemplate、renderMode。校验文件、尺寸、模板和 renderMode。核心模块：- components/ImageUploader.tsx- components/GeneratorWorkspace.tsx- components/PoseCanvas.tsx- components/PoseInstructions.tsx- components/PoseTemplateSelector.tsx- lib/pose/types.ts- lib/pose/uploadRules.ts- lib/pose/renderMode.ts- lib/pose/poseTemplates.ts- lib/pose/mockPose.ts- lib/pose/analyzeImage.ts- lib/pose/overlayProvider.ts- app/api/generate-pose/route.ts数据结构使用 PoseGuide，坐标为 0-1 归一化 keypoints。OpenAI provider 使用 Images edits API，环境变量为 TINAPOSE_IMAGE_PROVIDER=openai、OPENAI_API_KEY、OPENAI_IMAGE_MODEL=gpt-image-2、OPENAI_IMAGE_QUALITY=low。未配置 OpenAI 时，用本地 SVG/Canvas fallback 绘制半透明模特。最后补 tests，运行 npm.cmd run test、npm.cmd run lint、npm.cmd run build，修复所有错误。

```
请在【pose】文件夹开发【TinaPose】项目。
技术栈使用 Next.js App Router、TypeScript、Tailwind CSS、shadcn/ui 风格组件、lucide-react、Vitest。
产品是拍照姿势助手：用户上传 JPG/PNG 背景图，最大 10MB，选择姿势模板，生成白色半透明模特参考图和中文拍摄指导，支持下载 PNG。
页面：
1. 首页 `/`：深色背景，固定顶部导航。模块为 Hero、生成器展示、案例、使用指南、适用场景、FAQ、CTA、Footer。导航包含：生成器、案例、使用指南、FAQ。不要价格区，不要核心功能区。案例标题为“不同场景案例”。首页图片保持原比例，不裁切。
2. 生成器 `/generator`：左侧上传和模板选择，中间预览与半透明模特，右侧中文指导。不要“姿势线稿”模式，不要 render mode 切换，一律用半透明模特。
3. API：`POST /api/generate-pose`，接收 multipart/form-data：image、width、height、poseTemplate、renderMode。校验文件、尺寸、模板和 renderMode。
核心模块：
- components/ImageUploader.tsx
- components/GeneratorWorkspace.tsx
- components/PoseCanvas.tsx
- components/PoseInstructions.tsx
- components/PoseTemplateSelector.tsx
- lib/pose/types.ts
- lib/pose/uploadRules.ts
- lib/pose/renderMode.ts
- lib/pose/poseTemplates.ts
- lib/pose/mockPose.ts
- lib/pose/analyzeImage.ts
- lib/pose/overlayProvider.ts
- app/api/generate-pose/route.ts

数据结构使用 PoseGuide，坐标为 0-1 归一化 keypoints。OpenAI provider 使用 Images edits API，环境变量为 TINAPOSE_IMAGE_PROVIDER=openai、OPENAI_API_KEY、OPENAI_IMAGE_MODEL=gpt-image-2、OPENAI_IMAGE_QUALITY=low。未配置 OpenAI 时，用本地 SVG/Canvas fallback 绘制半透明模特。
最后补 tests，运行 npm.cmd run test、npm.cmd run lint、npm.cmd run build，修复所有错误。
```

### 迭代后完整提示词：

请在【pose】文件夹开发【TinaPose】项目。开发文档见【D:\tinacode\pose】 里的CODEX_REBUILD_GUIDE.md页面设计见：VISUAL_SPEC.md参考页面：https://tinapose.vercel.app/

```
请在【pose】文件夹开发【TinaPose】项目。
开发文档见【D:\tinacode\pose】 里的CODEX_REBUILD_GUIDE.md
页面设计见：VISUAL_SPEC.md
参考页面：https://tinapose.vercel.app/
```

### 下载两个md文件，放到【pose】文件夹：

- 百度网盘链接:
- https://pan.baidu.com/s/1dJsF-EgrvFq-b9IaaFzCmg?pwd=m2te  提取码: m2te

![5-19 如何用Codex开发AI拍照姿势助手 配图](/kb-media/qianshao5/5-19/09.png)

![5-19 如何用Codex开发AI拍照姿势助手 配图](/kb-media/qianshao5/5-19/10.png)

![5-19 如何用Codex开发AI拍照姿势助手 配图](/kb-media/qianshao5/5-19/11.png)

![5-19 如何用Codex开发AI拍照姿势助手 配图](/kb-media/qianshao5/5-19/12.png)

![5-19 如何用Codex开发AI拍照姿势助手 配图](/kb-media/qianshao5/5-19/13.png)

## 三、应用上线：如何部署到云服务器上

### 提示词1：

把这个项目部署到vercel上，我已经安装了vercel cli

如果没有安装vercel cli，

### 提示词2：

安装Vercel CLI，把这个项目部署到vercel上。

![5-19 如何用Codex开发AI拍照姿势助手 配图](/kb-media/qianshao5/5-19/14.png)

部署成功。

---

## 反向链接

> 以下页面正向链接到本页（双向链接的另一半）。

- **AI小课**：[[5-18 如何从零搭建AI Agent智能体]], [[5-2 OpenClaw本地部署：打造你的AI数字员工]]