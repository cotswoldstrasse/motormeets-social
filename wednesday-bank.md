# Wednesday bank: posts we can repeat

Evergreen "for the sake of posting" posts for the **Wednesday 12:00** slot (Sam, 9 Dec 2026: "we can recycle them").
Use one when the rotation in `PLAYBOOK.md` has nothing strong and confirmed that week, and no spare is left in `spares/`.

## How to use it
1. Pick an entry whose **earliest reuse** date has passed (gap counted from the last time it went out, in `posts-log.md`). If several are due, take the one that's waited longest.
2. Do the entry's **check first**. If the check fails, skip it.
3. Reuse slides from the old folder where the entry says they still hold up; rebuild the dated ones with `kit/mm.py` using **today's** numbers and dates. Never repost a slide that shows an old date, count or "new"/"first" claim.
4. Follow the colour rule as usual (the old cover colour may not fit this week).
5. Log it in `posts-log.md` as type `repeat: <name>`, then update **Last out** below.
6. No more than **two bank repeats in a row** on Wednesdays. After two, the next Wednesday goes back to the rotation, even if it's a smaller post.

## Ready to repeat

| Post | Last out | Gap | Earliest reuse |
|---|---|---|---|
| Add your event | 2 Dec 2026 (also 21 Oct) | 6 weeks | 13 Jan 2027 |
| Get alerts (email alerts) | 28 Nov 2026 | 8 weeks | 27 Jan 2027 |
| Who we are (founder carousel) | 23 Dec 2026 (slides `2026-12-23-who-we-are/`, rebuild slide 3 counts) | 3 months | 24 Mar 2027 |
| Jam-packed map | 22 Oct 2026 | 3 months | 20 Jan 2027 |
| Rainy day museums | 28 Nov 2026 | 3 months, wet months only | 3 Mar 2027 (or Feb half-term if it's wet) |
| Weather forecast | 30 Dec 2026 (slides `2026-12-30-weather-forecast/`, from `spares/used/weather-forecast/`) | 3 months | 31 Mar 2027 |
| Explainer: autotests | 9 Dec 2026 | 6 months | 9 Jun 2027 |
| Venue spotlight: same venue again | The Motorist, 22 Oct 2026 | 6 months per venue | 22 Apr 2027 (The Motorist) |

### Add your event
- Old slides: `2026-12-02-add-your-event/`. Slides 2 ("Add yours in three steps") and 4 (yellow end) reuse as they are.
- Rebuild slide 1 (December counts) and slide 3 (Boxing Day / New Year's Day hook) with current counts and a seasonal hook, e.g. "Planning 2027?" in January, "Show season's coming" in March.
- Check: motormeets.co.uk/submit still works.

### Get alerts (email alerts)
- Old slides: `2026-11-28-email-alerts/`. Slide 2 ("Three taps") reuses as it is.
- Rebuild slide 1 without the "NEW" pill (e.g. "HOW IT WORKS" or "DID YOU KNOW"), and slide 3 without "the first one arrives on 3 December" (just "Lands every Thursday, turn it off any time").
- Check: the "Get alerts" bell still shows on a search, and email sending is well under Resend's 100 a day (a repeat brings sign-ups; Sam is warned at 70).

### Who we are (founder carousel)
- The October post was made by hand and isn't in this repo. Rebuild it from the launch facts in `carevents-crawler/social/launch-post/launch-captions.txt`: one simple list of every kind of UK car event, search by town or postcode, free, no sign-up needed to browse, run by petrolheads.
- Check: take the event and venue counts from the live homepage on the day. No "now live" or "just launched" wording.
- Good for new followers; worth doing once a quarter.

### Jam-packed map
- Also hand-made in October, not in the repo. Rebuild: a UK map of upcoming events with the real total on the day, plus a few region totals.
- Check: counts from Supabase on the day (`status = 'published'`, start date from today).

### Rainy day museums
- Old slides: `2026-11-29-rainy-museums/`. They have no dates, but **check each museum's opening on its own website** before reusing (winter closures). Drop or swap any that are shut.
- Variant to keep it fresh: swap in other motor museums we list (from `carevents_venues`), facts from their own sites only.
- Post it in a wet spell, not in a heatwave.

### Weather forecast
- Ready-made spare: `spares/weather-forecast/` (README has the caption and the check). Use it first, then it moves to `spares/used/`.
- Repeat 3 months later from `spares/used/weather-forecast/`, around when the spring meet season starts. Rebuild nothing unless the feature changed; re-do the README's check.

### Explainers
- Autotests: `2026-12-09-autotests-explained/`. Slides 2–3 ("What is an autotest?", "How you win") and the end slide reuse as they are. Rebuild the cover's last line ("Plus Christmas dates near you") and slide 4 with 3–5 real upcoming autotests from the database. Skip it if there aren't 3.
- **Not done yet, same format** (count as rotation explainers, not repeats): "What's a hill climb?" (season runs roughly April to October, so spring), "Your first track day", "Stage rallies for spectators". Each needs 3–5 real upcoming dates and its facts from the governing body or organisers' sites.

### Venue spotlight
- Already in the rotation. A venue can be spotlighted again after 6 months, with its line-up checked fresh on its own site. Prefer venues never featured.

## Not repeatable (dated content, already covered by the rotation)
Big ones this weekend, This week, Coming up this month, Under the hammer, What's on near you (regional). These are made fresh every time.

## Waiting on launch

### Members' calendar (Wednesday post when it goes live)
- **Status: WAITING. The feature is parked and not built.** Don't post or prepare slides until Sam says it's live.
- The idea (parked 9 Dec 2026): members see their saved events as a list or month view on /saved, and later get a subscribe link that puts them in their own phone calendar.
- Post shape: same as the email alerts launch (hook slide, "how it works" in three steps, what you get, yellow end slide) plus a story for the **How it works** highlight.
- Only describe what actually ships, checked on the live site on the day. If only the /saved view launches, don't mention calendar subscriptions.
- After the launch post, it joins the table above as a repeatable "how it works" post (gap 8 weeks).
