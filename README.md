# Bayuti LinkedIn Library

Approved LinkedIn posts for the Bayuti sales team, plus a daily news briefing with new post ideas. Every post here has been approved by Anouar and then SJ before it reaches the sales board.

## For the sales team

You don't need to use GitHub. Open the **Sales LinkedIn Library board** (link pinned in the sales channel), pick a post, fill the highlighted fields, click Copy and paste into LinkedIn.

Only copy posts marked **Approved**. Posts marked **Awaiting approval** are there so you can see what's coming.

## For Anouar and SJ

Every weekday morning a pull request called **Daily posts (date)** opens with the day's news briefing and up to three draft posts.

1. **Anouar** gets a GitHub email asking for a review. Open the pull request, read the files under *Files changed*, then click **Review changes** and choose **Approve** or **Request changes**. To query a single line, hover over it and click the blue **+** to comment.
2. Once Anouar approves, **SJ** is asked for a review automatically and does the same.
3. When both have approved, the pull request is merged and the posts appear on the board as Approved. The approval dates are recorded in `approvals.json`.

If either of you requests changes, Fofee edits the post on the same pull request and the approvals start again from Anouar.

## How the repo is organised

| Folder | What's in it |
| --- | --- |
| `posts/<pillar>/` | One file per post. Pillars: industry insights, home financing, investor engagement, partnership development, personal branding, trust and compliance |
| `news/` | One briefing per weekday: headlines, sources, and the angle for Bayuti |
| `sj/` | SJ's personal LinkedIn plan and post ideas for her own voice |
| `replies/` | The reply bank for comments and DMs |
| `approvals.json` | Who approved each post and when |
| `COMPLIANCE.md` | The rules every post follows |
| `SCHEDULE.md` | Posting schedule and process for the sales team |
| `CLAUDE.md` | Instructions for the automated morning scan and approval check |
| `scripts/build_board.py` | Builds the sales board from this repo |

## Post file format

```
---
id: "A2"
title: "Bayuti Score: how close are you?"
pillar: "home-financing"
owner: "Alex"
risk_warning: false
use: "Any time. Strong opener for new followers."
source: "library"
added: "2026-12-09"
---

The post text, exactly as it should be pasted into LinkedIn.
Fields to personalise go in [square brackets].
```
