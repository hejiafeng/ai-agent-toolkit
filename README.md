# AI Agent Toolkit

A small, transparent Python starter toolkit for planning and tracking multi-step AI-assisted work.

This project focuses on a practical principle: an agent should make its plan visible, track progress explicitly, and preserve a machine-readable record of work. It does **not** execute shell commands, access accounts, or perform network actions.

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
