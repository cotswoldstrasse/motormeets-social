# Motor Meets Instagram playbook

How the weekly @motormeetsuk posts are made. Every scheduled run starts fresh: read this whole file first and follow it exactly.

The site is https://motormeets.co.uk, a UK car events listing site. The owner is Sam. **Schedule every post to go live automatically at its slot (`"draft": false`).** Sam asked for this on 30 Nov 2026, after a draft was missed and never went out. He can still check or change a post in Metricool before it goes live.

## The weekly rhythm (3 posts a week plus 1 a month, Metricool allows 20 a month)

| Run (Europe/London) | Post goes out | Post |
|---|---|---|
| Sunday evening | Monday 08:00 | **This week**: midweek meets, Tue–Thu |
| Tuesday evening | Wednesday 12:00 | **The different one**, rotating (see below) |
| Thursday evening | Friday 09:00 | **Big ones this weekend**, Sat–Sun |
| 27th of the month, evening | 28th 12:00 | **Auctions next month**: monthly round-up (added 9 Dec 2026) |

This file is the only place the rules live. Each scheduled task just says which slot to make and points here, so to change how posts are made, change this file.

### What each run makes
- **Monday 08:00, "This week"** (run Sunday evening): the best midweek car events from Tuesday to Thursday, across the UK (or one strong region if it's quiet; rotate regions). Bike nights, club nights, track evenings, themed meets, auctions: varied and genuinely useful. A single slide or a short carousel (cover + up to 3 event slides + end slide). Story link sticker: https://motormeets.co.uk
- **Wednesday 12:00, "The different one"** (run Tuesday evening): pick from the rotation below. For auctions, check each auction house's own website for sale dates and standout lots with estimates (no lot photos). 3–6 slides, ending with the yellow end slide. In the message to Sam, say why you picked it. Story link sticker: https://motormeets.co.uk
- **Friday 09:00, "Big ones this weekend"** (run Thursday evening): Saturday and Sunday, like the 27 Nov post in `posts-log.md`. A cover listing 4 headline events with photo or icon tiles, then one slide per big event (or a combined slide for related events), then the yellow end slide. 4–6 slides. Pick the most exciting, varied events across the UK (racing, rallies, auctions, big shows, big meets). Story link sticker: https://motormeets.co.uk/?view=results&when=weekend
- **28th 12:00, "Auctions next month"** (run on the 27th, evening; Sam asked for this on 9 Dec 2026): every UK car auction in the following calendar month, in date order.
  - **Where to find them.** Our site's auction tag is thin (December 2026 had just 1 published auction for January, and that was plant machinery), so don't rely on it. Start with published events tagged `auction` (`carevents_event_tags` slug `auction`, id 25), then go through the auction houses' own websites: auction-house sources in `carevents_sources`, the auction handles in "Known-good Instagram handles", and the well-known UK classic and collector car houses (e.g. Anglia Car Auctions, Hampson, Historics, Mathewsons, H&H, Iconic, Bonhams|Cars, Brightwells, Silverstone Auctions, Charterhouse, SWVA, Morris Leslie, Car & Classic live sales). **Every date, venue and format is checked on the house's own website**. Leave out anything that isn't published there.
  - **Cars only.** Skip plant, commercial, groundcare and machinery sales, automobilia-only sales, and online-only listing sites with no sale date. Timed online sales by a real auction house are fine: say "online" and give the closing date.
  - **What goes in.** Aim for 5 to 10 sales. Cover: "Auctions in <Month>" with the list of dates and houses. Then one slide per week (or per 2–3 sales): date, house, venue (or "online"), and one standout lot with its published estimate where the catalogue is out. Never use lot photos (house rules): use icon tiles. Finish with the yellow end slide. 3–6 slides.
  - **Writing.** Follow "How we write", but Sam likes a few emoji and a medium-length caption here. One in the hook and the odd one in the list are fine, just not on every line. Caption: a short hook, one line per sale (date, house @handle, where, one detail), "All on motormeets.co.uk (link in bio)", 5 hashtags. Story link sticker: https://motormeets.co.uk
  - If fewer than 3 car auctions can be confirmed, don't post. Tell Sam what you found instead. In the message to Sam, list any auction house you found that isn't a source yet, so it can be added with `/add-source`.
  - The Wednesday "Under the hammer" slot shouldn't repeat this in the same week. If the round-up went out in the last 7 days, pick the next rotation option.

Each run is made the evening before so it picks up events added during the week. Don't make posts ahead of their slot.

**Wednesday rotation:** check `posts-log.md` and pick the next one that wasn't done in the last 3 Wednesdays:
1. **Under the hammer**: classic car auctions in the next 2–3 weeks, the 3–4 most interesting lots with estimates (aim for one a month).
2. **Venue spotlight**: one venue with lots of regular events and its weekly line-up. Prefer venues not featured before. Only spotlight a venue with a confirmed Instagram handle, and prefer one that posts often (see `comments/candidates.json`): it's the post a venue is most likely to share. When the last 3 Wednesdays didn't include one, pick it ahead of the explainer and "coming up" options.
3. **Explainer**: e.g. "What's a hill climb?", "Your first track day", "Autotests explained", with 3–5 real upcoming dates of that event type.
4. **Coming up this month**: the biggest shows and events in the next 4 weeks across the UK.
5. **Add your event**: for organisers. Send a link at motormeets.co.uk/submit and we'll pick up the details; every event is checked by a person before it goes live.

**Spares (ready-made posts in `spares/`):** if none of the rotation options has strong, confirmed material this week (e.g. no interesting auctions, nothing new to spotlight), use a spare instead. Each folder in `spares/` has the slides, a story image and a README with the caption and a check to do first. Use the slides as they are (copy them to the dated folder), do the README's check, and in `posts-log.md` log it with type "spare: <name>". Then move its folder to `spares/used/` so it isn't used twice. Never use a spare whose check fails. Only one spare at a time; prefer real rotation content when there is some.

**Repeat bank (`wednesday-bank.md`):** if there's no strong rotation material and no spare left, repeat an evergreen post from `wednesday-bank.md` whose gap has passed. It says which old slides can be reused, which must be rebuilt with today's numbers, and the check to do first. Log it as type "repeat: <name>" and update its "Last out" date. It also holds future posts waiting on a feature launch (e.g. the members' calendar): don't use those until Sam says the feature is live.

## Tagging to grow (Sam, 18 Dec 2026: "focus on insta posts where we can tag people, they may re-tag or follow")
Every account we tag gets a notification, and venues and organisers often reshare posts about themselves to their own followers. So:
- **Taggable first.** When two events are about as good, pick the one whose venue or organiser has an Instagram handle (`carevents_venues.instagram_url`, or `carevents_sources.instagram_url` for the event's `source_id`). Aim for every event slide in the Friday post to carry a tag. A real headline with no handle can still go in.
- **One collab invite per post.** Put the lead event's account in `instagramData.collaborators` (one username, a confirmed handle only, preferring an active account with a decent following). If they accept, the post shows on their grid too. In the message to Sam, say who was invited.
- **Story mentions.** In "Your steps", after the link sticker, tell Sam to add an **@mention** sticker for each tagged account (sticker icon → **Mention** → type the handle). A mention lets them reshare our story in one tap. List the handles in the message so he can copy them.
- **Keep score.** When Sam says an account shared or followed, note it in `posts-log.md` on that post's line (`shared: @handle`). Favour accounts that share when choosing between similar events.

## House rules (Sam's, non-negotiable)

- Write as **we/us**, never I/me.
- **Max 5 hashtags**, always ending `#motormeetsuk`.
- Slides are **1080×1440** (3:4). A carousel is 3–6 slides; a single post is 1 slide.
- **Rotate regions**; check `posts-log.md` so the same area isn't featured two weeks running. **Don't use Oxford/Oxfordshire as the featured area.** National round-ups are fine.
- **Only real facts**: dates, times, prices and venues from the Motor Meets database or the organiser's own website. Never invent or guess a time, price, lot or detail. If a fact isn't confirmed, leave it out.
- If the listing and the organiser's site disagree (e.g. poster says Saturday, listing says Sunday), leave that event out.
- Photos: only use an event's own listing image (it's the organiser's promo image for that event). Never use auction houses' lot photos. Crop out any text, dates or logos baked into the image. If a photo is low-res, a graphic, or just a logo, use an icon tile instead.
- Style: same as everything so far (green #123B29, yellow #F2B632, cream #F3F0E8, Barlow Condensed headlines, Archivo body, new wide-MM logo). Use `kit/mm.py`, which has all of this built in.
- **Cycle the colours. The grid must not look all green.** About **1 post in 3 has a cream or yellow first slide** (the first slide is what shows in the grid). Check the `cover` colour of the last few entries in `posts-log.md`: if the last two covers were green, this one's cover must be cream or yellow (alternate between cream and yellow when you do). For a light cover use `page(..., bg=CREAM)` or `page(..., bg=YELLOW)` with `top(label, on='cream')` / `top(label, on='yellow')`; the kit restyles text, cards and pills for light backgrounds automatically. `hero()` photos only suit green slides, so on a light cover use photo tiles in `tile_list()` instead. **The colour rule always wins over a hero photo:** if the cover has to be light this week, skip the hero and use photo tiles; if it's green, use a hero photo when a good one exists. Inner slides can stay green; the end slide is always yellow.

**Story images (1080×1920):** never print the web address on a story. It can't be tapped; Sam adds a real link sticker instead. End the story with a short call to action and a down arrow (e.g. "FIND ONE NEAR YOU ↓"), then leave the **bottom ~500px completely empty** so there's room for the link sticker and a row of @mention stickers. Feed slides keep "motormeets.co.uk" (captions say "link in bio").

## How we write (Sam, 9 Dec 2026: "they do feel a bit AI-like")

Captions and comments should read like a car person typed them on their phone, not like a brand. Plain, casual, British. Say the thing and stop.

- **Plain, medium length.** Ordinary words. Comments are usually two short sentences (not one-word replies, not paragraphs). Say it once. No build-up, no summing up.
- **Don't echo the post back.** Don't repeat what their caption already says ("A free mince pie and a trophy for the most modified car..."). Add something: an opinion, a car we'd like to see, a bit of knowledge.
- **Emoji are welcome** (Sam likes them, 9 Dec). One or two per comment where they fit, placed naturally, not stacked. Captions can keep an emoji at the start of each event line. Don't end every comment with the same emoji.
- **Go easy on exclamation marks.** At most one per caption or comment, and not on every comment in a batch.
- **Vary the shape.** Not every comment is compliment + emoji + question. Some are four words. Only ask a question if we'd actually want the answer.
- **No dashes as punctuation** (no em dash, no spaced en dash). Use a full stop or a comma.
- **No hype words or brochure phrases.** Banned: whether you're, what a way to, the perfect, unmissable, don't miss, epic, iconic, stunning, magical, incredible, amazing, absolutely, proper craftsmanship, a must, look no further, elevate, vibes, petrolheads unite, gearheads, something for everyone, buckle up, rev up, get ready, you won't want to miss, the ultimate, a feast for the eyes, a real treat, sounds like a blast, hope it's a busy one, Is there a favourite...?, Who's going?, What a...!, Love this!, Such a great..., Can't wait to see..., Looks amazing, Great to see..., Keep up the great work, Bravo
- **No threes for the sake of it** ("cars, coffee and community"). Lists are for real lists of events.
- **Before you finish, read it out loud.** If it sounds like an advert or a greetings card, cut it down.

Good: "Fingers crossed someone turns up in a Citroën SM tomorrow 🤞 We'd happily settle for a tidy 205 GTI though 😄" / "Lavant catches so many people out on their first track day 😅 Good tip from Jack, being patient on the way in is the hard bit."
Not like this: "Clever, quirky and occasionally questionable is the best kind of French 😄 Hoping a Citroën SM or two turns up tomorrow!"

## Tools you'll use

- **Supabase** (project `bmvsmdlexucbasfgabyn`) via the Supabase MCP `execute_sql`: event data.
- **Metricool** MCP: brand/blog id `7180180`, Instagram `motormeetsuk`, timezone Europe/London.
- **This repo** (`cotswoldstrasse/motormeets-social`): clone it, add the images, push. Images are served publicly from `https://raw.githubusercontent.com/cotswoldstrasse/motormeets-social/main/<folder>/<file>.jpg`, which is how Metricool gets them.
- **Event photos**: from the `event-images` branch of this repo (see step 3). Supabase storage isn't reachable from the cloud workspace, so don't try it directly.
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
- For the top picks, check the organiser's own website to confirm dates, times and prices before using them. **Search first, then fetch:** runs are unattended, and fetching a URL copied straight from the database needs Sam's approval, so it stalls and fails. Instead, WebSearch for the event (e.g. "Donington Stage Rally December 2026"), then WebFetch the organiser's page from the search results. Usually it's the same URL as `ticket_url`/`official_url`. If the organiser's own page can't be found or opened, leave out the details you can't confirm (or the whole event).

### 3. Get images (from the `event-images` branch; no browser needed)
A daily GitHub Action (`.github/workflows/mirror-event-images.yml`) copies the photo of every upcoming event (next 35 days) into the `event-images` branch of this repo. Fetch it:
```
git clone --depth 1 -b event-images https://github.com/cotswoldstrasse/motormeets-social /home/claude/event-images
```
`index.json` lists each event with a photo: `id`, `slug`, `title`, `start_date`, `url`, `file` (e.g. `<id>.webp`). Match on `slug` (= `carevents_events.slug`) or on the image id in `image_large_url` (`.../event-images/<id>-1200.webp`). Convert with PIL to JPG and **Read it to check it** before using it (crop out any baked-in text/dates/logos).
If an event you want isn't in the branch (e.g. added today), you can run the workflow on demand: `gh api -X POST repos/cotswoldstrasse/motormeets-social/actions/workflows/mirror-event-images.yml/dispatches -f ref=main`, wait for it to finish, then fetch the branch again. Otherwise use an icon tile.

### 4. Check Instagram handles
Use the known-good list below first. For anything else, take `carevents_venues.instagram_url` from the database, and if the built-in browser tools happen to be available, confirm it: go to https://www.instagram.com/ and fetch `/<handle>/` from the page (a real profile's title is `Name (@handle) • Instagram`; a missing one is just `Instagram`; reject obvious fakes with a handful of followers). If you can't confirm a handle, mention it in the caption only if it came from the database, and don't add it as an image tag. Never guess a handle.

### 5. Build and check the slides
```python
import sys; sys.path.insert(0, '/home/claude/motormeets-social/kit')
from mm import *
```
Build slides with `page()`, `top()`, `headline()`, `when()`, `card()`, `tile_list()`, `hero()`, `foot()`, `igf()`, `swipe()`, `end_slide()`, then `render(pages, outdir, name)`. It returns each slide's height: **anything over 1440 overflows**, so tighten it (smaller headline, less padding, fewer rows) and render again. Then `contact_sheet()` and **Read the sheet to check every slide by eye**: nothing cut off, nothing overlapping, text readable, no baked-in text from photos showing.

Formats that work:
- **Weekend / this week:** cover ("Big ones / this weekend" + `tile_list` of 4 events + `foot(swipe())`, plus a hero photo if the cover is green), then one slide per big event (headline, location, `when()`, a `card()` of details, `foot(igf(handle))`), then `end_slide()`.
- **Single-region weekend post:** one slide: hero photo, "This weekend in the / <REGION>", `tile_list` of 6 events, `foot('Full list, times & map')`.
- **Auction:** cover with the sales list, one slide per standout lot (year as eyebrow, model as headline, estimate huge in yellow, why it's interesting, card with sale/when/lot), end slide.

### 6. Upload the images
Save the final JPGs into a dated folder (e.g. `2026-12-04-weekend/slide-1.jpg`), commit and push:
```
git -C /home/claude/motormeets-social add -A
git -C /home/claude/motormeets-social commit -m "Add <post> images"
git -C /home/claude/motormeets-social push origin main
```

### 7. Schedule the Metricool post
`createScheduledPost` with blogId `7180180`, date = the posting slot above, and `info` like:
```json
{"draft": false, "autoPublish": true, "providers": [{"network":"instagram"}],
 "publicationDate": {"dateTime":"YYYY-MM-DDTHH:MM:00","timezone":"Europe/London"},
 "media": ["https://raw.githubusercontent.com/cotswoldstrasse/motormeets-social/main/<folder>/slide-1.jpg", "..."],
 "mediaAltText": ["short description of each slide", "..."],
 "text": "<caption>",
 "descendants": [], "firstCommentText": "", "hasNotReadNotes": false, "shortener": false, "smartLinkData": {"ids": []},
 "instagramData": {"type":"POST", "collaborators": [], "showReelOnFeed": true, "isAiGenerated": false,
   "carouselTags": {"0": [{"username":"handle","x":0.2,"y":0.975}, {"username":"handle2","x":0.45,"y":0.975}]}}}
```
**Tag placement:** tags show as bubbles when tapped, so keep them off the text. Put them along the very bottom strip of the slide (y 0.97–0.98), spread across x 0.15–0.85. Tag the venue/organiser on the slide about their event, and all of them on the cover. Max ~5 per slide.
**Always `"draft": false`** so it goes live automatically. The slot must be in the future: if it has already passed, use the next slot, or 10 minutes from now for a time-sensitive post.

Caption pattern (follow "How we write" above): a short plain hook line, one line per event (emoji, day, name, @venue and one key detail), a closing line or a real question if there is one worth asking, then "All on motormeets.co.uk (link in bio)", then 5 hashtags.

### 8. Log it and report
Append a line to `posts-log.md` (date, post type, region/topic, venues featured, **cover colour**, collab invite sent to, Metricool post id) and push.
Then finish with a short message for Sam. **Sam is new to Instagram and wants step-by-step instructions on every post, with anything different from usual pointed out clearly.** The message has:
- what the post is and when it's set to go out
- the Metricool link from the response (`plannerUrl`)
- anything left out and why, and whether images were used
- **"⚠️ Different this time:"** a line at the top for anything that isn't the normal routine (a story image to post by hand, a link sticker, a highlight to save to, a spare being used, a tag that couldn't be added). If nothing is different, say "Normal routine".
- **"Your steps"**, numbered, phone-level detail. The normal routine is:
  1. Nothing to approve: it's scheduled and will go out on its own. Optional: open it in Metricool (link above) to check the slides and caption, and edit it there before it goes out if anything's wrong.
  2. When it's posted, open it in Instagram, tap the paper plane → **Add to story** → sticker icon → **Link** → paste the story link for this slot (see "What each run makes"; write the actual link out in the message) → sticker icon → **Mention** → add each tagged account (list the @handles in the message) → **Your story**.
  3. Optional: tap **Highlight** on that story and add it to **This weekend** (weekend posts only).
  If there's a story image (announcements/spares), replace step 3 with: save the story image to your phone → Instagram **+** → **Story** → pick the image → sticker icon → **Link** → paste https://motormeets.co.uk → drag it into the gap under the arrow → **Your story** → then **Highlight** → the highlight named in the README.

## Known-good Instagram handles (checked)
mercedesbenzworld, historicsauctions, santapodraceway, croftcircuit, spedeworthmotorsports, arlington_stadium, caffeineandmachine, goodwoodmotorcircuit, theaubreyhalls, berwickservicestation, greatnorthernclassics, cadwellpark_msv, doningtonpark, newarkshowground, project.drive, mathewsonsclassiccarsltd (NOT dtmathewsons, which is deleted), manorparkclassics, angliacarauctions, hampsonauctions, thepistonclubhq, themotoristhub.

## Useful links
- Weekend search: https://motormeets.co.uk/?view=results&when=weekend
- Add an event: https://motormeets.co.uk/submit
- Venue pages: https://motormeets.co.uk/venue/<slug>
