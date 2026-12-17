"""Collect recent Instagram posts from venues and organisers for the comment-picks job.

The comment-picks task runs in a cloud workspace with no browser, so this script gathers
the posts for it through Instagram's official API (Business Discovery: a business
account, @motormeetsuk, may read other business/creator accounts' public posts).
Read-only: it never likes, comments or follows.

Handles come from:
  1. "Known-good Instagram handles" in PLAYBOOK.md
  2. EXTRA_HANDLES (workflow input): the task passes venues with published events in the
     next 7 days, from Supabase. (The site's data file and function are closed to other
     sites on purpose, so this script doesn't read them.)

Needs secrets IG_USER_ID (the @motormeetsuk Instagram account id) and IG_TOKEN.
Output: comments/candidates.json (posts from the last MAX_AGE_HOURS, newest first, plus
the handles that couldn't be read and why).
"""
import datetime, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request

GRAPH = 'https://graph.facebook.com/' + os.environ.get('GRAPH_VERSION', 'v25.0')
MAX_AGE_HOURS = int(os.environ.get('MAX_AGE_HOURS', '72'))
MAX_HANDLES = int(os.environ.get('MAX_HANDLES', '120'))  # API allows ~200 calls/hour
UA = {'User-Agent': 'motormeets-social-comments/1.0 (+https://github.com/cotswoldstrasse/motormeets-social)'}
HANDLE_RE = re.compile(r'^[a-z0-9._]{1,30}$')

ig_user = os.environ.get('IG_USER_ID', '').strip()
token = os.environ.get('IG_TOKEN', '').strip()
if not ig_user or not token:
    sys.exit('IG_USER_ID and IG_TOKEN secrets are not set')


def handle_from_url(url):
    m = re.search(r'instagram\.com/([A-Za-z0-9._]+)', url or '')
    h = m.group(1).lower() if m else ''
    return h if HANDLE_RE.match(h) and h not in ('p', 'reel', 'explore', 'stories') else ''


def known_good():
    text = open(os.path.join(os.path.dirname(__file__), '..', 'PLAYBOOK.md'), encoding='utf-8').read()
    m = re.search(r'## Known-good Instagram handles[^\n]*\n(.+?)\n', text)
    out = []
    for part in re.sub(r'\([^)]*\)', '', m.group(1) if m else '').split(','):
        h = part.strip().split(' ')[0].rstrip('.').lower()
        if HANDLE_RE.match(h):
            out.append(h)
    return out


def extra_handles():
    """Venue/organiser handles passed in by the comment-picks task (EXTRA_HANDLES, comma-separated),
    e.g. venues with published events in the next 7 days, which it reads from Supabase."""
    out = []
    for part in os.environ.get('EXTRA_HANDLES', '').split(','):
        h = handle_from_url(part) if 'instagram.com' in part else part.strip().lstrip('@').lower()
        if HANDLE_RE.match(h):
            out.append(h)
    return out


def discover(handle):
    fields = (f'business_discovery.username({handle})'
              '{username,name,followers_count,media.limit(8)'
              '{caption,permalink,timestamp,media_type,like_count,comments_count}}')
    q = urllib.parse.urlencode({'fields': fields, 'access_token': token})
    for attempt in range(3):
        try:
            body = urllib.request.urlopen(urllib.request.Request(f'{GRAPH}/{ig_user}?{q}', headers=UA), timeout=30).read()
            return json.loads(body)['business_discovery'], None
        except urllib.error.HTTPError as e:
            try:
                err = json.loads(e.read()).get('error', {})
            except Exception:
                err = {}
            code = err.get('code')
            if code in (4, 17, 32, 613) and attempt < 2:  # rate limited: back off
                time.sleep(60)
                continue
            if code == 190:  # bad or expired token: stop the whole run
                sys.exit(f'Instagram token rejected: {err.get("message")}')
            return None, err.get('message') or f'HTTP {e.code}'
        except Exception as e:
            return None, str(e)
    return None, 'rate limited'


def graph_get(path, params):
    q = urllib.parse.urlencode({**params, 'access_token': token})
    return json.loads(urllib.request.urlopen(urllib.request.Request(f'{GRAPH}/{path}?{q}', headers=UA), timeout=30).read())


def find_ig_user():
    """The id must be the Instagram business account's id (1784...), not a Facebook Page or user id.
    If the given one doesn't work, look it up from the Pages the token can see."""
    global ig_user
    try:
        graph_get(ig_user, {'fields': 'business_discovery.username(instagram){username}'})
        return
    except urllib.error.HTTPError as e:
        print(f'IG_USER_ID {ig_user} did not work (HTTP {e.code}); looking up the Instagram account id', file=sys.stderr)
    found = []
    try:
        for page in graph_get('me/accounts', {'fields': 'name,instagram_business_account{id,username}'}).get('data', []):
            iba = page.get('instagram_business_account')
            if iba:
                found.append((page.get('name'), iba.get('username'), iba['id']))
    except urllib.error.HTTPError as e:
        try:
            msg = json.loads(e.read()).get('error', {}).get('message')
        except Exception:
            msg = ''
        sys.exit(f'Could not list the Pages for this token (HTTP {e.code}: {msg}). Check its permissions.')
    print('Instagram accounts this token can see:', found, file=sys.stderr)
    mm = [f for f in found if (f[1] or '').lower() == 'motormeetsuk'] or found
    if not mm:
        sys.exit('The token sees no Facebook Page with a linked Instagram business account.')
    ig_user = mm[0][2]
    print(f'Using Instagram account id {ig_user} (@{mm[0][1]}). Set IG_USER_ID to this.', file=sys.stderr)


def show_permissions():
    try:
        perms = graph_get('me/permissions', {}).get('data', [])
        info = graph_get('debug_token', {'input_token': token}).get('data', {})
        exp = info.get('expires_at') or 0
        print('Token expires:', 'never' if exp == 0 else datetime.datetime.fromtimestamp(exp, datetime.timezone.utc).isoformat(), file=sys.stderr)
    except Exception as e:
        print(f'Could not read token expiry: {e}', file=sys.stderr)
    try:
        print('Token permissions:', sorted(p['permission'] for p in perms if p.get('status') == 'granted'), file=sys.stderr)
    except Exception as e:
        print(f'Could not read token permissions: {e}', file=sys.stderr)


find_ig_user()
show_permissions()
good = known_good()
upcoming = extra_handles()
handles = list(dict.fromkeys(good + upcoming))[:MAX_HANDLES]
since = datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(hours=MAX_AGE_HOURS)

posts, skipped = [], []
for h in handles:
    bd, err = discover(h)
    time.sleep(1)
    if not bd:
        skipped.append({'handle': h, 'why': err})
        continue
    for m in (bd.get('media') or {}).get('data', []):
        ts = datetime.datetime.strptime(m['timestamp'], '%Y-%m-%dT%H:%M:%S%z')
        if ts < since:
            continue
        posts.append({
            'handle': bd.get('username', h),
            'name': bd.get('name'),
            'followers': bd.get('followers_count'),
            'from_task_list': h in upcoming,
            'url': m.get('permalink'),
            'posted': m['timestamp'],
            'type': m.get('media_type'),
            'likes': m.get('like_count'),
            'comments': m.get('comments_count'),
            'caption': m.get('caption') or '',
        })

posts.sort(key=lambda p: p['posted'], reverse=True)
os.makedirs('comments', exist_ok=True)
with open('comments/candidates.json', 'w', encoding='utf-8') as f:
    json.dump({
        'generated_at': datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),
        'handles_checked': len(handles),
        'posts': posts,
        'not_read': skipped,
    }, f, ensure_ascii=False, indent=1)
print(f'{len(handles)} handles, {len(posts)} recent posts, {len(skipped)} not read')
