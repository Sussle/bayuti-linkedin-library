# Bayuti LinkedIn Library

Approved LinkedIn posts for the Bayuti sales team, plus a daily news briefing with new post ideas. Every post here has been approved by Anouar and then SJ before it reaches the sales board.

## For the sales team

You don't need to use GitHub. Open the **Sales LinkedIn Library board** (link pinned in the sales channel), pick a post, fill the highlighted fields, click Copy and paste into LinkedIn.

Only copy posts marked **Approved**. Posts marked **Awaiting approval** are there so you can see what's coming.

## For Anouar and SJ

Every weekday morning a pull request called **Daily posts (date)** opens with the day's news briefing and up to three draft posts. You review them on the **Sales LinkedIn Library board**, not on GitHub.

1. Open the board and go to **Posts**. A navy bar shows you are reviewing as Anouar or SJ and how many posts are waiting for you. Filter by **Awaiting approval**.
2. **Anouar** reviews first: click **Approve**, or **Request changes** and write what needs to change.
3. Once Anouar has approved a post, **SJ** can approve it too.
4. When every post in the pull request has both approvals, the approval check merges it and the posts show as Approved. The approval times are recorded in `approvals.json`.

An approval counts only for the exact text you approved. If Fofee edits a post after a change request, it goes back to Anouar. The board owner chooses who reviews as Anouar and SJ in the **Reviewers on this board** panel. You need contributor access to the board (not view only) for your clicks to save.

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
