# Privacy and Security Policy

## Zero Personal Data Collected
This repository holds only static Markdown and config files plus a local packaging/validation script (`scripts/build_releases.py`). It has no server, no analytics, no forms, and collects **zero** personal data. The maintainer is **not** a Data Fiduciary under Section 2(i) of the Digital Personal Data Protection Act, 2023 (DPDP Act).

## Why Issues, Discussions and Wiki Are Disabled
People use these skills alongside sensitive personal tax records (ITRs, AIS, Form 16, foreign bank and broker statements). **GitHub Issues, Discussions, and Wiki are turned off** so nobody accidentally posts PAN, Aadhaar, account numbers, or personal tax details on a public, search-indexed page.

## No 1-on-1 Support (Never Send Tax Files Here)
- The maintainer does not offer personal tax, FEMA, or legal help over email, DMs, or pull requests. Unsolicited tax files or personal queries will be deleted unread.
- Never post PAN, Aadhaar, passport details, DOB, account numbers, or screenshots of tax documents in pull requests, commits, or forks.
- Never save personal tax files, `review_state.md`, `itr_review_state.md`, `itr_rules_<period>.md`, `official_refs_cache.md`, or draft CSVs inside a cloned copy of this repo. Always work in a separate, non-Git, non-synced local folder.

## Pure Markdown Packages (Zero Code)
Every downloadable skill package (`*-skill.zip` and `*-prompt.md`) contains **only original plain-text Markdown** (`*-skill.zip` unpacks to `SKILL.md` and `references/*.md`, and `*-prompt.md` is a single combined Markdown file with the same instructions). There are zero scripts, zero binaries, zero macros, and zero copied government PDFs inside the skill packages (the repository's `scripts/build_releases.py` and `SHA256SUMS.txt` sit separately). You can inspect every Markdown file in a plain text editor (after unzipping `*-skill.zip`) and verify hashes against `SHA256SUMS.txt` on the Releases page.

## Honest Note on Cloud AI Privacy
Turning off chat history and training reduces exposure, but does not make cloud AI zero-retention or legally privileged:
- Cloud AI vendors typically keep short safety/abuse logs (often 72 hours to 30 days) even when history is off.
- Desktop AI agents in "Local Mode" still send any file text they read to cloud AI models.
- Use your own judgment on what personal data to share, and mask sensitive IDs or passwords if you do not want to send them to cloud AI.
