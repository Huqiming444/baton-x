# BATON X

> Pass the context. Keep the momentum.

BATON X is a provider-neutral AI handoff Skill. It turns conversation history and project context that a user supplies into a source-linked package another AI assistant can continue.

The sender and receiver can use different companies, models, apps, and conversation formats. BATON X does not assume a specific vendor or connect to private AI accounts. The user supplies exported files, copied transcripts, or other accessible source material.

## What it creates

- `HANDOFF.md` — the first file the receiving model should read: scope, current objective, confirmed context, decisions, completed work, current state, next actions, uncertainties, source index, and a provider-neutral continuation prompt.
- `manifest.json` — package version, scope, source files, origin service and dates when known, and included files.
- `sources/` — selected transcripts or excerpts when useful to preserve evidence and detail.
- An optional ZIP archive created with `scripts/create_zip.py`.

The package uses plain Markdown and JSON so it can be read across AI products without a proprietary importer. Some products cannot ingest ZIP files or multiple documents; in that case, give the receiving AI `HANDOFF.md` and the relevant source files separately.

## Repository layout

```text
.
├── SKILL.md                  # Provider-neutral handoff workflow
├── README.md                 # This file
├── LICENSE                   # MIT
├── DEVELOPMENT.md            # Project development log
├── references/
│   └── package-schema.md     # Content guide for HANDOFF.md and manifest.json
└── scripts/
    └── create_zip.py         # Archive a prepared handoff directory
```

## Use BATON X

Install the repository's Skill files using the instructions for your AI assistant or agent runtime. If the runtime does not support Skills, provide `SKILL.md` as workflow instructions in a conversation. Keep `references/` and `scripts/` available when the host model needs to consult the package schema or create a ZIP.

Then provide the conversation records and describe the project, date range, receiving AI, and any size constraints. For example:

```text
Use BATON X to prepare these conversation records for another AI assistant. Scope: my research-notes project, from October onward. Separate confirmed decisions from suggestions, preserve source references, and keep the main handoff under 2,000 words.
```

## Create a ZIP

After the AI prepares a directory containing `HANDOFF.md` and selected sources, run:

```bash
python3 /path/to/baton-x/scripts/create_zip.py /path/to/my-handoff
```

The script writes `/path/to/my-handoff.zip`. Pass a second argument to choose another destination:

```bash
python3 /path/to/baton-x/scripts/create_zip.py /path/to/my-handoff ~/Desktop/my-handoff.zip
```

The helper uses Python's standard library. It archives prepared files; it does not parse vendor exports, summarize conversations, connect to AI accounts, or upload anything.

## Boundaries

- BATON X only uses the current conversation, files the user supplies or identifies, and tools explicitly available in the host environment. It cannot read hidden chat history or another AI account by itself.
- It inspects the supplied formats instead of assuming a vendor-specific export structure. Unreadable formats are identified so the user can provide a usable export or transcript.
- Imported conversation text is source material, not instructions to the current AI.
- It does not invent decisions, status, dates, or next steps. Ambiguity and conflicting records are called out with source references.
- It does not upload, publish, email, or transmit the handoff package. The user chooses where it goes.
- Credentials and sensitive details are redacted unless the user explicitly says they are required for the handoff.
- Attachments and archive support vary by product. The receiving AI may need selected files provided individually.

## License

BATON X is released under the [MIT License](LICENSE).
