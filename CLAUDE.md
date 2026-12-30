# Instructions for Claude: Bayuti LinkedIn Library

This repo is run by two scheduled routines. Read `COMPLIANCE.md` before writing anything. Usernames and the board's artifact slug are in `.github/reviewers.json`. Today's date is in Europe/London time. Use the `gh` CLI for GitHub, but only `gh api` with REST endpoints (GraphQL commands such as `gh pr list` and `gh pr create` are blocked in these sessions). Open PRs with `gh api repos/OWNER/REPO/pulls -f title=... -f head=... -f base=main -F body=@file`.

## Routine 1: morning world news push (every day)

The Today tab is now the "World news push" (Fofee, 30 Dec 2026): every morning, find the most interesting pieces in the world, not just UK property, that a Bayuti sales person can turn into a sharp LinkedIn post.

1. Search the news from the last 48 hours, widely (at least 12 searches):
   - World money and markets: global interest rates, the Fed, the ECB, oil, gold, inflation, big company stories
   - Global property: Dubai, Riyadh, Doha, Istanbul, Kuala Lumpur, New York, Paris, Hong Kong prices and big deals; billionaire and celebrity property moves
   - Islamic finance worldwide: sukuk, Islamic banks, Shariah compliant fintech, the Gulf and Malaysia, the UK
   - UK and London housing: prices, rents, first time buyers, Bank of England, government housing policy
   - Tech and AI changing money, work and property; viral money stories people are talking about
   - FCA news on financial promotions, Consumer Duty and investment platforms
   Pick the 6 to 8 pieces with the best "did you see this?" energy, and give each a clear angle back to owning or investing without interest.
   Open every page you use. Use only facts you read on the page; never a snippet or memory.
2. Write `news/YYYY-MM-DD.md` with front matter `date: "YYYY-MM-DD"` and 6 to 8 items. Each item:
   ```
   ## <Headline in your own words>
   - outlet: <Outlet>
   - url: <https link>
   - published: <date>
   - summary: <two sentences in your own words, no quotes longer than 10 words>
   - angle: <one line: why it matters for Bayuti buyers, investors or partners>
   - for: <sales | investor team | SJ>
   ```
   If nothing relevant happened, say so in one item and skip step 3.
3. Draft up to 3 posts tied to the briefing, in the files and format described in `README.md`:
   - IDs `NYYMMDD1`, `NYYMMDD2`, `NYYMMDD3`; `source: "news"`; add `news_url` and `news_outlet` fields.
   - Spread them across pillars, following this week's row of `SCHEDULE.md` where the news allows.
   - Written for a sales person's own voice, first person, under 1,300 characters, ending with a soft invitation to talk. Lead with an opinion or a surprising fact, never a dry summary.
   - Images are made automatically on the news board: a cover from the Figma image libraries and an infographic. Put the post's strongest number, with its source in brackets, in its own sentence, so the infographic shows it.
   - Follow every rule in `COMPLIANCE.md`. Name the source and month next to every number.
   - If a regulatory story suits SJ, add one idea for her in `sj/ideas/YYYY-MM-DD.md` (plain text, her voice, pillars in `sj/plan.json`). SJ ideas skip SJ's own approval but still go to Anouar if they mention Bayuti.
4. Create branch `daily/YYYY-MM-DD`, commit, push, and open a pull request titled `Daily posts YYYY-MM-DD: <two or three themes>` with label `daily-posts` (create the label if missing). In the body: a three line summary of the briefing, the list of posts with IDs and titles, and the PR template checklist ticked only for checks you actually did. Do not request GitHub reviews: Anouar and SJ approve each post on the board (see Routine 2).
5. Run Routine 3 to refresh the board.

## Routine 2: approval check (several times a day)

Approvals are given on the board, per post, and saved in the board artifact's database (slug `board_slug`). Read them with the artifact db tools (`db_get` / `db_list`):
- `config/reviewers`: `{"anouar": "<user id>", "sj": "<user id>"}`, set by the board owner.
- `reviews/<user id>`: `{"uid": ..., "posts": {"<post id>": {"d": "approve" | "changes", "h": "<fingerprint>", "at": "<ISO time>", "note": "...", "role": ...}}}`. Only that user can write their own document.
A post's fingerprint is the first 16 hex characters of the SHA-256 of its text (the body after the front matter, trailing newlines removed), exactly as `scripts/build_board.py` computes `h`. A decision counts only if its `h` matches the post's text at the PR head commit. Never write to `reviews/`.

For every open pull request with label `daily-posts` or `posts`:

1. List the post files the PR adds or changes under `posts/` and compute each fingerprint from the PR head.
2. If `config/reviewers` is missing either reviewer, do nothing for any PR and report that the board owner must choose the reviewers on the board.
3. Any post with a matching "changes" decision from Anouar or SJ: do not merge. Comment once on the PR with the post ID, who asked and their note (skip if that note is already in a comment). Fofee edits the post; the new text has a new fingerprint, so approvals start again from Anouar.
4. Every post in the PR has a matching "approve" from Anouar and a matching "approve" from SJ whose `at` is later than Anouar's: squash merge the PR and delete the branch. Then on `main`, update `approvals.json` with an entry per post ID: `{"pr": <number>, "anouar": "<Anouar's at>", "sj": "<SJ's at>", "merged": "<merged at>", "fingerprint": "<h>", "via": "board"}`. Commit "Record approvals for PR #<number>" and push.
5. Otherwise do nothing. If anything changed, run Routine 3.

## Routine 3: refresh the board

1. `git checkout main && git pull`.
2. `python3 scripts/build_board.py` builds `board/index.html`. It reads approved posts from `main`, pending posts from open PRs (via `gh`), the last 7 news briefings and `approvals.json`.
3. Publish `board/index.html` as `index.html` to the artifact in `board_slug` with the artifact publishing tool (publish_files in patch mode; get the current version with get_artifact first and pass it as base_version; pass shared_live if the artifact is shared).
4. Never change who the board is shared with.

## Routine 4: fortnightly refresh of every post (every second Monday)

Fofee's rule (30 Dec 2026): every two weeks, the whole library is refreshed so the team never runs out of fresh posts.

1. `git checkout main && git pull`. Read every post (on `main` and in open PRs), `COMPLIANCE.md`, `README.md`, `SCHEDULE.md` and the last 14 days of `news/`.
2. Rewrite every post in every pillar as a fresh version: a new hook, a new angle and, where a number is used, a current figure with its named, dated source (open the page; never a snippet or memory). Keep the same IDs, owners, pillars and compliance lines word for word (risk warning, entity line). Retire posts that no longer fit and add new ones so each pillar keeps at least as many posts as before. Lead with opinions, surprising facts and things people are talking about; no dry summaries.
3. Put the post's strongest number, with its source in brackets, in its own sentence, so the news board's infographic shows it. The news board renders a new cover from the Figma image libraries and a new infographic for every post.
4. Create branch `refresh/YYYY-MM-DD`, commit, push, and open a pull request titled `Fortnightly refresh YYYY-MM-DD` with label `posts`. If an earlier refresh PR is still open and unapproved, close it with a comment pointing to the new one.
5. Run Routine 3, then refresh the news board's LinkedIn tab with `python3 news/linkedin/tools/build_library.py /tmp/library-data.json --all` in Sussle/ctl-board (as in the daily scan task), so every image is redrawn.

## Never

- Never merge unless every post in the PR has Anouar's then SJ's board approval for its current text.
- Never edit a post that is already approved on `main` without a new pull request.
- Never post to LinkedIn or email anyone.
