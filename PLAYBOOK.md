# Motor Meets Instagram playbook

How the weekly @motormeetsuk posts are made. Every scheduled run starts fresh: read this whole file first and follow it exactly.

The site is https://motormeets.co.uk, a UK car events listing site. The owner is Sam. He approves every post himself in Metricool, so **you only ever create drafts. Never publish or schedule a live post.**

## The weekly rhythm (3 posts a week, Metricool allows 20 a month)

| Run (Europe/London) | Post goes out | Post |
|---|---|---|
| Sunday evening | Monday 08:00 | **This week**: midweek meets, Tue–Thu |
| Tuesday evening | Wednesday 12:00 | **The different one**, rotating (see below) |
| Thursday evening | Friday 09:00 | **Big ones this weekend**, Sat–Sun |

**Wednesday rotation:** check `posts-log.md` and pick the next one that wasn't done in the last 3 Wednesdays:
1. **Under the hammer**: classic car auctions in the next 2–3 weeks, the 3–4 most interesting lots with estimates (aim for one a month).
2. **Venue spotlight**: one venue with lots of regular events and its weekly line-up. Prefer venues not featured before.
3. **Explainer**: e.g. "What's a hill climb?", "Your first track day", "Autotests explained", with 3–5 real upcoming dates of that event type.
4. **Coming up this month**: the biggest shows and events in the next 4 weeks across the UK.
5. **Add your event**: for organisers. Send a link at motormeets.co.uk/submit and we'll pick up the details; every event is checked by a person before it goes live.

## House rules (Sam's, non-negotiable)

- Write as **we/us**, never I/me.
- **Max 5 hashtags**, always ending `#motormeetsuk`.
- Slides are **1080×1440** (3:4). A carousel is 3–6 slides; a single post is 1 slide.
- **Rotate regions**; check `posts-log.md` so the same area isn't featured two weeks running. **Don't use Oxford/Oxfordshire as the featured area.** National round-ups are fine.
- **Only real facts**: dates, times, prices and venues from the Motor Meets database or the organiser's own website. Never invent or guess a time, price, lot or detail. If a fact isn't confirmed, leave it out.
- If the listing and the organiser's site disagree (e.g. poster says Saturday, listing says Sunday), leave that event out.
- Photos: only use an event's own listing image (it's the organiser's promo image for that event). Never use auction houses' lot photos. Crop out any text, dates or logos baked into the image. If a photo is low-res, a graphic, or just a logo, use an icon tile instead.
- Style: same as everything so far (green #123B29, yellow #F2B632, cream #F3F0E8, Barlow Condensed headlines, Archivo body, new wide-MM logo). Use `kit/mm.py`, which has all of this built in. Alternate the end slide yellow; vary cover backgrounds over the weeks (green with hero photo, cream, yellow).

## Tools you'll use

- **Supabase** (project `bmvsmdlexucbasfgabyn`) via the Supabase MCP `execute_sql`: event data.
- **Metricool** MCP: brand/blog id `7180180`, Instagram `motormeetsuk`, timezone Europe/London.
- **This repo** (`cotswoldstrasse/motormeets-social`): clone it, add the images, push. Images are served publicly from `https://raw.githubusercontent.com/cotswoldstrasse/motormeets-social/main/<folder>/<file>.jpg`, which is how Metricool gets them.
- **Built-in browser on Sam's computer** (mcp__remote-devices__Claude_Browser__* tools), if available: the only way to download event images (Supabase storage isn't reachable from the cloud container) and to check Instagram handles. If it's not available, make the post with icon tiles only and say so in your final message.
- Playwright + Chromium are pre-installed for rendering; `kit/mm.py` uses them.

## Step by step

### 1. Set up
```
git clone --depth 1 https://github.com/cotswoldstrasse/motormeets-social /home/claude/motormeets-social
```
Read `posts-log.md` to see what was posted recently.

### 2. Find the events
Tables: `carevents_events e` join `carevents_venues v on v.id = e.venue_id`. Use `e.status = 'published'`.
Useful columns: `e.title, e.start_date, e.end_date, e.start_time, e.price_text, e.is_free, e.ticket_url, e.official_url, e.image_kind, e.image_width, e.image_large_url, e.slug, v.name, v.town, v.postcode, v.instagram_url, v.facebook_url, v.website_url, v.latitude, v.longitude`.
- Note: `official_url` is sometimes a feed/sitemap; the real event page is usually `ticket_url`.
- Region from postcode area: `upper((regexp_match(trim(v.postcode),'^([A-Za-z]{1,2})'))[1])`.
- Event images: `image_large_url` looks like `.../event-images/<id>-1200.webp`; `-320.webp` also exists for tiles. `image_kind` is 'photo' or 'graphic'.
- Picks should be the most interesting, varied events (racing, rallies, shows, auctions, big meets), not five identical cars & coffee mornings. Avoid repeating the same venue every week.
- For the top picks, check the organiser's own website (WebFetch on `ticket_url`/`official_url`) to confirm dates, times and prices before using them.

### 3. Get images (only if the browser tools are available)
Open https://motormeets.co.uk/ in the built-in browser, then fetch the image there and return it as base64:
```js
const b = await fetch('https://bmvsmdlexucbasfgabyn.supabase.co/storage/v1/object/public/event-images/<id>-1200.webp').then(r=>r.blob());
JSON.stringify({img: await new Promise(r=>{const f=new FileReader();f.onload=()=>r(f.result);f.readAsDataURL(b)}), pad:'x'.repeat(200000)})
```
The padding forces the result into a tool-results file. Decode it from that file with `python3 -I` (regex `base64,([A-Za-z0-9+/=]+)`), save as JPG, and Read it to check it before using it.

### 4. Check Instagram handles (only if the browser tools are available)
In the browser, go to https://www.instagram.com/ and fetch `/<handle>/` from the page: a real profile returns a title like `Name (@handle) • Instagram`, a missing one returns just `Instagram`. Reject obvious fakes (a handful of followers, no posts). Known-good handles are listed below. Never tag a handle you couldn't confirm.

### 5. Build and check the slides
```python
import sys; sys.path.insert(0, '/home/claude/motormeets-social/kit')
from mm import *
```
Build slides with `page()`, `top()`, `headline()`, `when()`, `card()`, `tile_list()`, `hero()`, `foot()`, `igf()`, `swipe()`, `end_slide()`, then `render(pages, outdir, name)`. It returns each slide's height: **anything over 1440 overflows**, so tighten it (smaller headline, less padding, fewer rows) and render again. Then `contact_sheet()` and **Read the sheet to check every slide by eye**: nothing cut off, nothing overlapping, text readable, no baked-in text from photos showing.

Formats that work:
- **Weekend / this week:** cover (hero photo + "Big ones / this weekend" + `tile_list` of 4 events + `foot(swipe())`), then one slide per big event (headline, location, `when()`, a `card()` of details, `foot(igf(handle))`), then `end_slide()`.
- **Single-region weekend post:** one slide: hero photo, "This weekend in the / <REGION>", `tile_list` of 6 events, `foot('Full list, times & map')`.
- **Auction:** cover with the sales list, one slide per standout lot (year as eyebrow, model as headline, estimate huge in yellow, why it's interesting, card with sale/when/lot), end slide.

### 6. Upload the images
Save the final JPGs into a dated folder (e.g. `2026-12-04-weekend/slide-1.jpg`), commit and push:
```
git -C /home/claude/motormeets-social add -A
git -C /home/claude/motormeets-social commit -m "Add <post> images"
git -C /home/claude/motormeets-social push origin main
```

### 7. Create the Metricool DRAFT
`createScheduledPost` with blogId `7180180`, date = the posting slot above, and `info` like:
```json
{"draft": true, "autoPublish": true, "providers": [{"network":"instagram"}],
 "publicationDate": {"dateTime":"YYYY-MM-DDTHH:MM:00","timezone":"Europe/London"},
 "media": ["https://raw.githubusercontent.com/cotswoldstrasse/motormeets-social/main/<folder>/slide-1.jpg", "..."],
 "mediaAltText": ["short description of each slide", "..."],
 "text": "<caption>",
 "descendants": [], "firstCommentText": "", "hasNotReadNotes": false, "shortener": false, "smartLinkData": {"ids": []},
 "instagramData": {"type":"POST", "collaborators": [], "showReelOnFeed": true, "isAiGenerated": false,
   "carouselTags": {"0": [{"username":"handle","x":0.2,"y":0.975}, {"username":"handle2","x":0.45,"y":0.975}]}}}
```
**Tag placement:** tags show as bubbles when tapped, so keep them off the text. Put them along the very bottom strip of the slide (y 0.97–0.98), spread across x 0.15–0.85. Tag the venue/organiser on the slide about their event, and all of them on the cover. Max ~5 per slide.
**Always `"draft": true`.** Never create a non-draft post.

Caption pattern: a short hook line, one line per event with emoji, day, name, @venue and one key detail, then a question ("Where are you heading? 👇"), then "Every event is on motormeets.co.uk (link in bio)", then 5 hashtags.

### 8. Log it and report
Append a line to `posts-log.md` (date, post type, region/topic, venues featured, Metricool post id) and push.
Then finish with a short message for Sam:
- what the post is and when it's set to go out
- the Metricool link from the response (`plannerUrl`)
- anything left out and why, and whether images were used (if the browser wasn't available, say so)
- a reminder: check it, switch it from draft to scheduled, and after it posts share it to the story with a link sticker.

## Known-good Instagram handles (checked)
mercedesbenzworld, historicsauctions, santapodraceway, croftcircuit, spedeworthmotorsports, arlington_stadium, caffeineandmachine, goodwoodmotorcircuit, theaubreyhalls, berwickservicestation, greatnorthernclassics, cadwellpark_msv, doningtonpark, newarkshowground, project.drive, mathewsonsclassiccarsltd (NOT dtmathewsons, which is deleted), manorparkclassics, angliacarauctions, hampsonauctions, thepistonclubhq, themotoristhub.

## Useful links
- Weekend search: https://motormeets.co.uk/?view=results&when=weekend
- Add an event: https://motormeets.co.uk/submit
- Venue pages: https://motormeets.co.uk/venue/<slug>
