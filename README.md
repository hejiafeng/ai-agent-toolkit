# AI Agent Toolkit

A small, transparent Python starter toolkit for planning and tracking multi-step AI-assisted work.

This project focuses on a practical principle: an agent should make its plan visible, track progress explicitly, and preserve a machine-readable record of work. It does **not** execute shell commands, access accounts, or perform network actions.

## 朋友圈 Skill

**朋友圈 Skill**：按个人表达画像创作、规划和优化朋友圈，兼顾人设、专业信任与销售转化。能主动从真实日常找选题、检查近期重复，并按目标复盘内容；默认约 5 条/天，可按素材在 3–8 条间调整，附 8 组执行模板。

- 安装入口：[朋友圈 Skill（GitHub）](https://github.com/hejiafeng/ai-agent-toolkit/tree/main/skills/ai-yidao-pengyouquan)
- Skill 目录：[`skills/ai-yidao-pengyouquan/`](skills/ai-yidao-pengyouquan/)
- 一键复制给支持 Skill 安装的 AI：  
  `请从 GitHub 安装这个 skill：https://github.com/hejiafeng/ai-agent-toolkit/tree/main/skills/ai-yidao-pengyouquan`

兼容性说明：Codex 等支持 `SKILL.md` 技能目录的工具可以直接安装。豆包、ChatGPT、Claude、MUSE 等平台是否能一键安装，取决于该平台是否支持导入 Skill；若不支持，可将目录中的 `SKILL.md` 和模板内容导入其自定义指令或智能体知识库。仅发送网址不会让所有平台自动安装。

## Features

- Create structured task plans from the command line.
- Track task status (`todo`, `doing`, `done`, `blocked`).
- Store plans as local JSON files.
- Print a readable progress summary.
- Validate task updates and preserve a simple audit trail.

## Requirements

- Python 3.10+
- No third-party runtime dependencies

## Quick start

```bash
python -m agent_toolkit.cli init demo.json --title "Prepare a research brief"
python -m agent_toolkit.cli add demo.json --task "Collect source material"
python -m agent_toolkit.cli add demo.json --task "Compare evidence"
python -m agent_toolkit.cli list demo.json
python -m agent_toolkit.cli update demo.json --id 1 --status doing
python -m agent_toolkit.cli summary demo.json
```

Run tests:

```bash
python -m unittest discover -s tests -v
```

## Data format

Each plan contains a title, creation timestamp, tasks, and an event log. Task IDs are stable within a plan.

## Safety and scope

This is a local planning utility, not an autonomous agent runtime. It does not run generated code, execute commands, access credentials, or make claims that a task was completed without an explicit status update.

## Roadmap

- [ ] Optional Markdown export
- [ ] Task dependencies
- [ ] Import/export validation
- [ ] Integration adapters behind explicit user approval

## Contributing

Issues and pull requests are welcome. Please include tests for behavior changes and describe any safety implications.

## License

MIT. See [LICENSE](LICENSE).
