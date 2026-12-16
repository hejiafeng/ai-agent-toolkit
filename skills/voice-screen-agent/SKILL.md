# Voice Screen Agent（语音控屏）

> 基于开源项目 Freefall 微调：https://github.com/walidboulanouar/freefall（MIT License，作者 walidboulanouar）。本 skill 是中文使用说明与自媒体工作流适配，不复制其代码；使用原项目请保留 MIT 出处。

## 是什么
OpenAI Skydive 的开源平替：语音 + 屏幕 agent，你说话，它移动光标点击操作。支持任意模型（OpenAI / Claude / Gemini / OpenRouter / 本地模型），macOS 14+ 为主，Windows/Linux 预览版。

## 自媒体场景用法
- 语音操控剪辑软件：说“把这段删掉、加字幕、导出竖屏”，边说边执行
- 批量发布：语音指挥打开平台、填标题、加标签（发布前人工确认）
- 素材整理：语音让它把下载素材按选题归档
- 直播辅助：后台模式不抢鼠标，语音查数据、回评论草稿

## 安全规矩（必须）
1. 先 Dry-run 试跑，看它计划点哪，确认再放行
2. 删除/发送/发布类动作二次确认
3. 密码管理器、私聊窗口加入排除清单，不进屏幕采集
4. 国内使用接 DeepSeek 等国产模型 API，或本地 Ollama 离线跑

## 安装（原项目）
见原仓库 README：https://github.com/walidboulanouar/freefall
