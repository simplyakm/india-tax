# Privacy and Security Policy

## Zero Personal Data Collected
This repository holds only static Markdown and config files plus a local packaging/validation script (`scripts/build_releases.py`). It has no server, no analytics, no forms, and collects **zero** personal data. The maintainer is **not** a Data Fiduciary under Section 2(i) of the Digital Personal Data Protection Act, 2023 (DPDP Act).

## Why Issues, Discussions and Wiki Are Disabled
People use these skills alongside sensitive personal tax records (ITRs, AIS, Form 16, foreign bank and broker statements). **GitHub Issues, Discussions, and Wiki are turned off** so nobody accidentally posts PAN, Aadhaar, account numbers, or personal tax details on a public, search-indexed page.

## No 1-on-1 Support (Never Send Tax Files Here)
- The maintainer does not offer personal tax, FEMA, or legal help over email, DMs, or pull requests. Unsolicited tax files or personal queries will be deleted unread.
- Spotted a tax-rule update or typo? Pull requests containing **zero personal data** are welcome.
- Never post PAN, Aadhaar, passport details, DOB, account numbers, or screenshots of tax documents in pull requests, commits, or forks.
- Never save personal tax files, local progress notes (`review_state.md`, `itr_review_state.md`), session rule caches (`itr_rules_<period>.md`, `official_refs_cache.md`), or draft CSVs inside a cloned copy of this repo. Always work in a separate, non-Git, non-synced local folder.

## Pure Markdown Packages (Zero Bundled Scripts)
Every downloadable skill package (`*-skill.zip` and `*-prompt.md`) contains **only original plain-text Markdown** (`*-skill.zip` unpacks to `SKILL.md` and `references/*.md`, and `*-prompt.md` is a single combined Markdown file with the same instructions). There are zero bundled scripts, zero executables, zero macros, and zero copied government PDFs inside the skill packages. The repository packager (`scripts/build_releases.py`) is never invoked by either skill, and when you enable your AI app's built-in calculator or code tool, the AI runs its own basic arithmetic inside its sandbox rather than running any code from this repo. You can inspect every Markdown file in a plain text editor (after unzipping `*-skill.zip`) and verify hashes against `SHA256SUMS.txt` on the Releases page.

## Honest Note on Cloud AI Privacy
This repo collects zero data, but the AI app you choose sees whatever you upload:
- Consumer AI defaults often retain chat history for months (and may use chats to improve models) unless you turn off chat history/training or use a temporary/private chat.
- Even with history and training off, cloud AI vendors typically keep short safety/abuse logs (often 72 hours to 30 days), and AI chats carry no legal privilege in India.
- Desktop AI agents in "Local Mode" still send any file text they read to cloud AI models.
- Use your own judgment on what personal data to share, use a personal account if you prefer (work or school workspaces may allow admin access), and mask sensitive IDs or passwords if you do not want to send them to cloud AI.
