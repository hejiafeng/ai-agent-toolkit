# AgentPhone（给 AI 开美国手机号）

> 基于开源项目 AgentPhone Skill 微调：https://github.com/AgentPhone-AI/skills（MIT License）。本 skill 是中文使用说明与工作流适配，不复制其代码；使用原项目请保留 MIT 出处。官网：https://agentphone.ai

## 是什么
给 AI agent 开美国/加拿大真实手机号：收发短信、拨打和接听语音电话、创建 AI 语音 agent、webhook 接收来电来信事件。通过 MCP 或 REST API 接入 Claude Code 等 agent 工具。

## 费用（2026-12 实测口径，以官网为准）
- 新用户注册送 $5 额度，不用绑卡即可开通
- 号码月租 $3/月，从账户余额扣除
- 通话 13¢/分钟起、短信 2¢/条起，均从余额扣
- 余额不足时号码在计费周期末释放，需提前在控制台充值续费

## 用法
1. 安装 skill（原项目）：`npx skills.sh install agentphone`
2. 认证二选一：MCP 托管服务器 OAuth 浏览器登录（推荐），或设置环境变量 `AGENTPHONE_API_KEY`
3. 在 agent 里下指令创建 agent 并购买号码，之后即可让它收发短信、打电话、读短信会话、查用量

## 适用场景
- 注册海外服务收验证码，不用求人借号
- 给 AI 客服/外呼 agent 配真实号码
- 自动化短信通知与回复监听（webhook，不用轮询）

## 安全规矩（必须）
1. API key 只放环境变量或保险库，绝不写进仓库、聊天记录或公开文件
2. 号码、账号邮箱等个人信息不进公开仓库
3. 外呼和群发短信前人工确认对象与内容，遵守当地通信法规
4. 盯余额：续费日前确认余额够扣 $3，避免号码被释放

## 安装与文档（原项目）
见原仓库 README 与 SKILL.md：https://github.com/AgentPhone-AI/skills
