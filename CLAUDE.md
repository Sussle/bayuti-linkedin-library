# Instructions for Claude: Bayuti LinkedIn Library

This repo is run by two scheduled routines. Read `COMPLIANCE.md` before writing anything. Usernames and the board's artifact slug are in `.github/reviewers.json`. Today's date is in Europe/London time. Use the `gh` CLI for GitHub, but only `gh api` with REST endpoints (GraphQL commands such as `gh pr list` and `gh pr create` are blocked in these sessions). Open PRs with `gh api repos/OWNER/REPO/pulls -f title=... -f head=... -f base=main -F body=@file`.

## Routine 1: morning news scan (weekdays)

1. Search the news from the last 48 hours on:
   - UK house prices and rents (ONS, HM Land Registry, Halifax, Nationwide, Rightmove, Zoopla)
   - Bank of England rate decisions and housing policy
   - First time buyers and home ownership in Manchester, Bradford, Birmingham and London
   - Islamic finance and Shariah compliant property in the UK
   - FCA news on financial promotions, Consumer Duty, crowdfunding and investment platforms
   - UK proptech and fintech
   Open every page you use. Use only facts you read on the page; never a snippet or memory.
2. Write `news/YYYY-MM-DD.md` with front matter `date: "YYYY-MM-DD"` and 4 to 6 items. Each item:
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
   - Written for a sales person's own voice, first person, under 1,300 characters, ending with a soft invitation to talk.
   - Follow every rule in `COMPLIANCE.md`. Name the source and month next to every number.
   - If a regulatory story suits SJ, add one idea for her in `sj/ideas/YYYY-MM-DD.md` (plain text, her voice, pillars in `sj/plan.json`). SJ ideas skip SJ's own approval but still go to Anouar if they mention Bayuti.
4. Create branch `daily/YYYY-MM-DD`, commit, push, and open a pull request titled `Daily posts YYYY-MM-DD: <two or three themes>` with label `daily-posts` (create the label if missing). In the body: a three line summary of the briefing, the list of posts with IDs and titles, and the PR template checklist ticked only for checks you actually did. Request review from **Anouar only**.
5. Run Routine 3 to refresh the board.

## Routine 2: approval check (several times a day)

For every open pull request with label `daily-posts` or `posts`:

1. Read the reviews. Count only each reviewer's latest review, and only approvals whose `commit_id` matches the PR head commit.
2. Anouar has approved and SJ has no review on the head commit and is not yet requested: request a review from SJ and comment "Anouar approved. Over to SJ."
3. Anyone requested changes on the head commit: do nothing (Fofee edits). If new commits arrive after a change request, request Anouar again.
4. Both Anouar and SJ have approved the head commit, Anouar first: squash merge the PR and delete the branch. Then on `main`, update `approvals.json` with an entry per post ID in the PR: `{"pr": <number>, "anouar": "<approved at>", "sj": "<approved at>", "merged": "<merged at>"}`. Commit "Record approvals for PR #<number>" and push.
5. If anything changed, run Routine 3.

## Routine 3: refresh the board

1. `git checkout main && git pull`.
2. `python3 scripts/build_board.py` builds `board/index.html`. It reads approved posts from `main`, pending posts from open PRs (via `gh`), the last 7 news briefings and `approvals.json`.
3. Publish `board/index.html` as `index.html` to the artifact in `board_slug` with the artifact publishing tool (publish_files in patch mode; get the current version with get_artifact first and pass it as base_version; pass shared_live if the artifact is shared).
4. Never change who the board is shared with.

## Never

- Never merge without both approvals on the head commit.
- Never edit a post that is already approved on `main` without a new pull request.
- Never post to LinkedIn or email anyone.
