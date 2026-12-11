# Daily Walk With The Lord

This repository serves a bilingual Bible-reading PWA. Use the existing checkout. Run
`PORT=3000 make run` for local development and `.venv/bin/python -m pytest tests/ -q`
for tests. If necessary, create the virtual environment with `make venv` and install
`requirements.txt` and pytest. The existing `make publish` target regenerates PDF-based
Survey content. For Book Study, use `scripts/build_book_plan.py`.

Follow [the Book Study workflow](plans/books/WORKFLOW.md) for chapter and introduction
changes. Codex uses the role definitions in `.codex/agents/`, which point to the
canonical role instructions shared with Claude Code in `.claude/agents/`. Where
named agents are unavailable, spawn a fresh general-purpose agent and give it the
canonical instructions for one role. Keep the author and each reviewer in separate
agents. Stop if independent agents cannot run. Apply the findings and obtain any
required rechecks before handing the cleared files to the mechanical publisher.

Use the workflow's release gates and verify the requested entries on the deployed
site before reporting publication. Keep unrelated changes and unreviewed drafts
out of the release.
