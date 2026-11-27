"""Copy photos for upcoming Motor Meets events into ./out so they can be pushed to the
`event-images` branch. The weekly post tasks run in a cloud workspace that can reach GitHub
but not Supabase storage, so they fetch photos from that branch instead.

Output: out/<image-id>.webp (1200px) and out/index.json listing every event with a photo.
"""
import json, os, re, sys, datetime, urllib.request

SUPABASE = 'https://bmvsmdlexucbasfgabyn.supabase.co'
# Publishable (public, read-only) key; the website itself ships it to every visitor.
KEY = os.environ.get('SUPABASE_PUBLISHABLE_KEY', 'sb_publishable_nhkhy88rvvUQObheTgZVQw_5xAudvu2')
DAYS = int(os.environ.get('DAYS_AHEAD', '35'))

today = datetime.date.today()
end = today + datetime.timedelta(days=DAYS)
q = (f'{SUPABASE}/rest/v1/carevents_events?select=slug,title,start_date,image_large_url,image_kind,image_width'
     f'&status=eq.published&start_date=gte.{today}&start_date=lte.{end}&image_large_url=not.is.null&limit=5000')
req = urllib.request.Request(q, headers={'apikey': KEY, 'Authorization': f'Bearer {KEY}'})
rows = json.load(urllib.request.urlopen(req, timeout=60))
print(f'{len(rows)} upcoming events with images ({today} to {end})')

os.makedirs('out', exist_ok=True)
index, seen, ok, fail = [], set(), 0, 0
for r in rows:
    m = re.search(r'event-images/([a-z0-9]+)-', r['image_large_url'] or '')
    if not m:
        continue
    iid = m.group(1)
    index.append({'id': iid, 'slug': r['slug'], 'title': r['title'], 'start_date': r['start_date'],
                  'kind': r['image_kind'], 'width': r['image_width'], 'file': f'{iid}.webp'})
    if iid in seen:
        continue
    seen.add(iid)
    for size in (1200, 800, 320):
        try:
            data = urllib.request.urlopen(f'{SUPABASE}/storage/v1/object/public/event-images/{iid}-{size}.webp', timeout=60).read()
            open(f'out/{iid}.webp', 'wb').write(data); ok += 1
            break
        except Exception:
            continue
    else:
        fail += 1
json.dump(index, open('out/index.json', 'w'), indent=1)
print(f'downloaded {ok} images, {fail} failed')
if ok == 0 and rows:
    sys.exit(1)
