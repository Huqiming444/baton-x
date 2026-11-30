# Handoff package schema

Use this as a content guide, not a rigid form. Omit sections with no evidence and label missing information rather than filling gaps.

## `HANDOFF.md`

1. **Purpose and scope** — project/task and which period or conversations are represented.
2. **Current objective** — what the user is trying to achieve now.
3. **Background and confirmed context** — durable facts, preferences, constraints, and definitions that matter to the work. Preserve the user's language unless they request another language.
4. **Decisions made** — decision, rationale if recorded, and source reference.
5. **Work completed** — concrete outcomes and artifact paths/links if present in the supplied material.
6. **Current state** — what exists, what is blocked, and the last known status with date where available.
7. **Next actions** — only actions the user or prior conversation actually agreed to; distinguish suggestions from commitments.
8. **Open questions and uncertainty** — unresolved choices, conflicting records, stale or unverified facts.
9. **Sources** — short index linking to selected source records. Use filenames alongside links because some AI interfaces do not resolve relative links.
10. **Prompt for the receiving model** — ask it to read the handoff, consult cited sources when needed, honor current user instructions over historical preferences, and confirm stale or ambiguous details before acting. Keep the prompt provider-neutral.

## `manifest.json`

```json
{
  "format": "AI Handoff Pack",
  "version": 1,
  "created_at": "ISO-8601 timestamp",
  "scope": "project and date range",
  "sources": [
    {
      "file": "sources/001-example.md",
      "title": "Original conversation title",
      "origin": "origin service or unknown",
      "date": "date or unknown",
      "included_as": "full transcript, excerpt, or summary"
    }
  ],
  "files": ["HANDOFF.md", "manifest.json"]
}
```

Keep the package plain-text-first (Markdown and JSON) so models can read it without a proprietary importer. Include binary attachments only when they are relevant and available; reference their filenames and explain omissions.
