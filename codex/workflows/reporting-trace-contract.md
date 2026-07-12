# Reporting Trace Contract

Status: template
Updated: 2026-07-12

## Purpose

Work traces preserve reusable material for weekly reviews, advisor updates, stakeholder briefings, and project status reports without turning every execution session into a polished report.

The trace chain is:

```text
last plan -> work done -> evidence -> interpretation -> next plan -> questions
```

## Layout

```text
reports/
  templates/
    work-trace.md
    status-update.md
  work-traces/
    <project>/
      YYYY-MM-DD-<task-id-or-slug>.md
```

Create or update a trace when work changes task state, produces reusable evidence, resolves a blocker, creates a decision point, or will need future explanation.

Skip traces for trivial commands, credentials, disposable caches, or work the operator explicitly keeps out of durable notes.

## Required Content

- `Last Plan`
- `Work Done`
- `Evidence`
- `Interpretation`, separating fact, inference, and uncertainty
- `Decisions / Open Decisions`
- `Next Plan`
- `Questions For Next Meeting`

Task cards and traces should link to each other. Keep large artifacts in their maintained project or artifact repository and link them instead of copying them into this console.

## Privacy

Do not store credentials, private raw transcripts, sensitive personal identifiers, restricted full text, or bulky raw logs. Use sanitized summaries and approved artifact paths.
