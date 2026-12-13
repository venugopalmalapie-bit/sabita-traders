# Instructions for Claude

Before any work on this repository, read the claude.ai project document `claude/PROJECT-CONTEXT.md` (project "Client Sabita Traders - Tractor and Agri Equipment Dealer") and follow it. When a decision is made, add it to that document.

Repository basics:
- Static site on GitHub Pages; English pages at the root, Odia pages in `or/`.
- Many pages hold both static markup and an escaped JavaScript template copy of the same content; edit both.
- Before a batch of changes, push a backup branch; add an entry to `CHANGELOG.md`; keep `sitemap.xml`, `llms.txt` and `llms-full.txt` in step.
- IndexNow runs automatically on push (`.github/workflows/indexnow.yml`).
- Nothing goes live without Venu's approval.
