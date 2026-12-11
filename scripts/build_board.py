#!/usr/bin/env python3
"""Build board/index.html from the repo: approved posts on main, pending posts in open PRs, news briefings."""
import glob, json, os, re, subprocess, sys
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
CFG = json.load(open('.github/reviewers.json'))


def parse_post(raw, path):
    m = re.match(r'^---\n(.*?)\n---\n\n?(.*)$', raw, re.S)
    if not m:
        print('skip, no front matter:', path, file=sys.stderr)
        return None
    meta = {}
    for line in m.group(1).splitlines():
        if ':' not in line:
            continue
        k, v = line.split(':', 1)
        v = v.strip()
        try:
            meta[k.strip()] = json.loads(v)
        except Exception:
            meta[k.strip()] = v.strip('"')
    meta['text'] = m.group(2).rstrip('\n')
    meta.setdefault('pillar', path.split('/')[1] if path.count('/') >= 2 else '')
    return meta


def sh(*args):
    try:
        return subprocess.run(args, capture_output=True, text=True, check=True).stdout
    except Exception as e:
        print('command failed:', ' '.join(args), e, file=sys.stderr)
        return None


def to_board(meta, status, **extra):
    return {
        'id': str(meta.get('id', '')), 'title': meta.get('title', ''), 'cat': meta.get('pillar', ''),
        'owner': meta.get('owner', 'Anyone'), 'warn': bool(meta.get('risk_warning')),
        'use': meta.get('use', ''), 'text': meta['text'], 'status': status,
        'source': meta.get('source', 'library'), 'news_url': meta.get('news_url', ''),
        'news_outlet': meta.get('news_outlet', ''), 'added': meta.get('added', ''), **extra,
    }


approvals = json.load(open('approvals.json')) if os.path.exists('approvals.json') else {}
posts = []
for path in sorted(glob.glob('posts/*/*.md')):
    meta = parse_post(open(path).read(), path)
    if meta:
        posts.append(to_board(meta, 'approved', approval=approvals.get(str(meta.get('id')), {})))
known = {p['id'] for p in posts}

# Pending posts from open pull requests
prs = sh('gh', 'pr', 'list', '--state', 'open', '--json', 'number,url,title,reviews,reviewRequests,headRefOid', '--limit', '50')
for pr in json.loads(prs) if prs else []:
    n = pr['number']
    if sh('git', 'fetch', '-q', 'origin', f'pull/{n}/head:refs/remotes/pr/{n}') is None:
        continue
    files = sh('git', 'diff', '--name-only', '--diff-filter=AM', f'main...refs/remotes/pr/{n}', '--', 'posts/') or ''
    head = pr.get('headRefOid')
    latest = {}
    for r in pr.get('reviews', []):
        latest[r['author']['login'].lower()] = r
    def ok(user):
        r = latest.get(str(user).lower())
        return bool(r and r['state'] == 'APPROVED' and r.get('commit', {}).get('oid', head) == head)
    changes = any(r['state'] == 'CHANGES_REQUESTED' for r in latest.values())
    stage = 'changes' if changes else ('sj' if ok(CFG['anouar']) else 'anouar')
    for f in files.split():
        if not f.endswith('.md'):
            continue
        raw = sh('git', 'show', f'refs/remotes/pr/{n}:{f}')
        meta = parse_post(raw, f) if raw else None
        if meta and str(meta.get('id')) not in known:
            posts.append(to_board(meta, 'pending', pr=pr['url'], pr_number=n, stage=stage))

# News briefings, newest first, last 7
news = []
for path in sorted(glob.glob('news/*.md'), reverse=True)[:7]:
    raw = open(path).read()
    date = os.path.basename(path)[:10]
    items = []
    for block in re.split(r'^## ', raw, flags=re.M)[1:]:
        lines = block.strip().splitlines()
        item = {'headline': lines[0].strip()}
        for ln in lines[1:]:
            mm = re.match(r'^- (\w+): (.*)$', ln.strip())
            if mm:
                item[mm.group(1)] = mm.group(2).strip()
        items.append(item)
    news.append({'date': date, 'items': items})

ideas = []
for path in sorted(glob.glob('sj/ideas/*.md'), reverse=True)[:5]:
    ideas.append({'date': os.path.basename(path)[:10], 'text': open(path).read().strip()})

data = {
    'cats': json.load(open('posts/pillars.json'))['cats'],
    'posts': posts,
    'replies': json.load(open('replies/reply-bank.json')),
    'news': news,
    'sj': json.load(open('sj/plan.json')),
    'sj_ideas': ideas,
    'brand': json.load(open('brand/brand.json')) if os.path.exists('brand/brand.json') else None,
    'built': datetime.now(timezone.utc).isoformat(timespec='minutes'),
}
if os.environ.get('BOARD_PENDING'):
    for p in posts:
        p.update(status='pending', stage='anouar')
blob = json.dumps(data, ensure_ascii=False).replace('<', '\\u003c')
html = open('board/template.html').read().replace('__DATA__', blob)
open('board/index.html', 'w').write(html)
print(f"built board: {sum(p['status']=='approved' for p in posts)} approved, "
      f"{sum(p['status']=='pending' for p in posts)} pending, {len(news)} briefings")
