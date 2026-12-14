# Daily Walk With The Lord

This repository serves a bilingual Bible-reading PWA. Use the existing checkout. Run
`PORT=3000 make run` for local development and `.venv/bin/python -m pytest tests/ -q`
for tests. If necessary, create the virtual environment with `make venv` and install
`requirements.txt` and pytest. The existing `make publish` target regenerates PDF-based
Survey content. For Book Study, use `scripts/build_book_plan.py`. It also generates the static
`study/` pages and `sitemap.xml`. Include those outputs in each publication commit.

Follow [the Book Study workflow](plans/books/WORKFLOW.md) for chapter and introduction
changes. Codex uses the role definitions in `.codex/agents/`, including a dedicated bilingual author. The reviewers and publisher share
the canonical role instructions used by Claude Code in `.claude/agents/`. Where
named agents are unavailable, spawn a fresh general-purpose agent and give it the
canonical instructions and the model and reasoning effort from that role’s TOML file. Keep the author and each reviewer in separate
agents. Stop if independent agents cannot run. Apply the findings and obtain any
required rechecks before handing the cleared files to the mechanical publisher.

Use the workflow's release gates and verify the requested entries on the deployed
site before reporting publication. Keep unrelated changes and unreviewed drafts
out of the release.
