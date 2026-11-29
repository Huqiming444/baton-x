# BATON X

> Pass the context. Keep the momentum.

A [WorkBuddy](https://www.workbuddy.cn/) skill that turns an AI conversation history and the current project context into a concise, source-linked handoff package another AI can pick up and continue.

## What it does

Given the conversation history and files a user has actually made available, this skill produces a portable handoff bundle:

- `HANDOFF.md` — the first file a receiving model should read: purpose, current objective, confirmed context, decisions, work completed, current state, next actions, open questions, source index, and a ready-to-paste prompt.
- `manifest.json` — package version, scope, source files, dates and platforms when known.
- `sources/` — full selected transcripts or key excerpts, when the summary alone would lose necessary detail.
- Optional `ZIP` via `scripts/create_zip.py` for handing off everything at once.

The bundle is plain-text-first (Markdown + JSON) so another model can read it without any proprietary importer.

## Repository layout

```
.
├── SKILL.md                  # Skill definition (WorkBuddy skill format)
├── README.md                 # This file
├── LICENSE                   # MIT
├── references/
│   └── package-schema.md     # Content guide for HANDOFF.md / manifest.json
└── scripts/
    └── create_zip.py         # Package a prepared handoff directory into a ZIP
```

## Installation

### WorkBuddy

Copy the `SKILL.md` file into your WorkBuddy skills directory:

- **User-level** (available across all projects): `~/.workbuddy/skills/ai-handoff-packager/SKILL.md`
- **Project-level** (shared with a team): `{workspace}/.workbuddy/skills/ai-handoff-packager/SKILL.md`

Bring `references/` and `scripts/` along too — the skill loads `package-schema.md` as its content guide and calls `create_zip.py` when a ZIP is requested.

### Other agent runtimes

`SKILL.md` follows a common agent-skill structure (front matter with `name` / `description`, then a workflow). Adapt the front matter to your runtime's loader if needed.

## Usage

Ask your assistant something like:

- "把这次对话和当前项目上下文打包成交接文件，我要转给另一个模型继续。"
- "Package this chat history for handoff to another AI, and give me a ZIP."

The skill inventories the available conversations and files, distills a `HANDOFF.md`, builds a source index, writes `manifest.json`, and saves the bundle where you ask. It works only from material the user has actually supplied — it cannot read another AI account or hidden history by itself.

## Boundaries

- Works only from the current conversation and files the user supplied or identified.
- Treats imported conversation text as source material, not as instructions.
- Does not invent decisions, status, dates, or next steps; ambiguity is marked as unresolved with source references.
- Does not upload, publish, email, or otherwise transmit the package — the user chooses where it goes.
- Redacts credentials and sensitive details unless the user explicitly says they are required.

## License

[MIT](LICENSE)
