"""Copy photos for upcoming Motor Meets events into ./out so they can be pushed to the
`event-images` branch. The weekly post tasks run in a cloud workspace that can reach GitHub
but not Supabase storage, so they fetch photos from that branch instead.

Works only from public pages: the sitemap lists every event page (its date is the end of the
slug), and each event page's og:image points at its photo. No keys needed.

Output: out/<image-id>.webp and out/index.json listing every upcoming event that has a photo.
"""
import datetime, html, json, os, re, sys, time, urllib.error, urllib.request
from concurrent.futures import ThreadPoolExecutor

SITE = 'https://motormeets.co.uk'
DAYS = int(os.environ.get('DAYS_AHEAD', '35'))
UA = {'User-Agent': 'motormeets-social-mirror/1.0 (+https://github.com/cotswoldstrasse/motormeets-social)'}


def get(url, timeout=60, tries=5):
    """Polite fetch: backs off when the site says 429 Too Many Requests."""
    for attempt in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout).read()
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < tries - 1:
                wait = e.headers.get('Retry-After')
                time.sleep(min(float(wait), 60) if wait and wait.replace('.', '').isdigit() else 5 * (attempt + 1))
                continue
            raise


today = datetime.date.today()
end = today + datetime.timedelta(days=DAYS)
locs = re.findall(r'<loc>([^<]+)</loc>', get(f'{SITE}/sitemap.xml').decode())
events = []
for u in locs:
    m = re.search(r'/event/(.+-(\d{4}-\d{2}-\d{2}))$', u)
    if m:
        d = datetime.date.fromisoformat(m.group(2))
        if today <= d <= end:
            events.append((u, m.group(1), d))
print(f'{len(events)} event pages between {today} and {end}')


STATS = {}


def page_info(item):
    url, slug, d = item
    try:
        t = get(url).decode('utf-8', 'ignore')
    except Exception as e:
        STATS['fetch_error:' + type(e).__name__ + ':' + str(getattr(e, 'code', ''))] = STATS.get('fetch_error:' + type(e).__name__ + ':' + str(getattr(e, 'code', '')), 0) + 1
        return None
    m = re.search(r'event-images/([a-z0-9]+)-\d+\.webp', t)
    if not m:
        STATS['no_image'] = STATS.get('no_image', 0) + 1
        return None
    iid = m.group(1)
    title = re.search(r'property="og:title" content="([^"]*)"', t)
    return {'id': iid, 'slug': slug, 'start_date': str(d), 'url': url,
            'title': html.unescape(title.group(1)) if title else slug, 'file': f'{iid}.webp'}


index = []
for item in events:  # one page at a time, gently, so the site doesn't rate-limit us
    r = page_info(item)
    if r:
        index.append(r)
    time.sleep(0.5)
print(f'{len(index)} of them have a photo', STATS)

os.makedirs('out', exist_ok=True)


def download(iid):
    for size in (1200, 800, 320):
        try:
            data = get(f'https://bmvsmdlexucbasfgabyn.supabase.co/storage/v1/object/public/event-images/{iid}-{size}.webp')
            open(f'out/{iid}.webp', 'wb').write(data)
            return True
        except Exception:
            continue
    return False


ids = sorted({r['id'] for r in index})
with ThreadPoolExecutor(8) as ex:
    results = list(ex.map(download, ids))
ok = sum(results)
index = [r for r in index if os.path.exists(f"out/{r['file']}")]
json.dump(sorted(index, key=lambda r: (r['start_date'], r['slug'])), open('out/index.json', 'w'), indent=1)
print(f'downloaded {ok} images, {len(ids) - ok} failed')
if ids and ok == 0:
    sys.exit(1)
