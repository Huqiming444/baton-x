# Development log

## 2026-11-28 — Initial handoff-packager prototype

- Defined the goal: make prior AI work portable to a different model.
- Drafted a local-first prototype that accepted conversation exports and wrote Markdown/JSON into a ZIP.
- Explored a browser interface for import and export.
- The early desktop launch was not successful in the development environment, and the prototype was not validated against real exports.

## 2026-11-29 — Skill-first MVP

- Moved semantic curation into an Agent Skill so a capable host model can distinguish user-confirmed facts from prior model suggestions.
- Added a schema for `HANDOFF.md` and `manifest.json`, with source references, project status, decisions, next steps, and uncertainty.
- Added `scripts/create_zip.py` to archive a prepared handoff directory using Python's standard library.
- Added privacy boundaries: process only user-supplied files and do not publish source conversations or credentials.

## 2026-11-30 — Provider-neutral workflow

- Generalized the Skill description, workflow, README, and package schema for history from any AI assistant or model.
- Replaced provider-specific assumptions with input inspection and explicit handling for unreadable formats.
- Kept the output provider-neutral: Markdown, JSON, source references, and an optional ZIP.
- Clarified that the Skill itself cannot access hidden account history; users provide exports or transcripts.

## Next work

- Evaluate with representative exports from different AI systems and document which input structures are readable.
- Improve preservation of branching conversations and attachments where the source format allows it.
- Add a review step for the generated handoff before the user creates the final ZIP.
