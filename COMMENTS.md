# Comment picks (for Sam to paste)

Sam wants a few posts from venues/organisers to comment on as @motormeetsuk. **You never post, like or comment yourself.** You find the posts and write the comments; Sam copies and pastes them.

## Finding posts
- **Without a browser (default):** start the GitHub workflow "Instagram comment candidates" (`ig-candidates.yml` on main), wait for it to finish (usually 2–5 minutes), `git pull`, and read `comments/candidates.json`. It holds the last 3 days' posts from the known-good handles and from venues with events in the next 7 days, read through Instagram's official API (read-only). Each post has the handle, followers, link, date, likes, comment count and full caption. `not_read` lists handles the API couldn't read (personal accounts, wrong handles). If the run fails or the file is older than 3 hours, tell Sam in one line and stop. Never fetch instagram.com pages from the cloud workspace.
- **With the built-in browser (fallback only, if Sam asks):** open instagram.com profiles, `find` "/p/" for post links, open a post, and read its caption with JS: `document.querySelector('meta[property="og:description"]').content`. Don't call Instagram's API endpoints from the browser.
- Venues to check: the known-good handles in PLAYBOOK.md, plus `instagram_url` of venues with published events in the next 7 days (Supabase). Prefer smaller venues/clubs (under ~20k followers) and posts from the last 2 days. Also prefer accounts in our latest post or the next one being made (the last lines of `posts-log.md`), so they've seen us before or after the tag (Sam, 18 Dec 2026: tagging to grow).
- Skip: posts already in `comments-log.md`, anything sad/serious (closures, deaths, accidents), giveaways, pure adverts for unrelated products, posts with comments turned off, and venues commented on in the last 7 days.
- Aim for 5 picks across different venues/regions. Don't use Oxford/Oxfordshire venues more than once a week.

## Writing the comments
- **Follow "How we write" in PLAYBOOK.md** (Sam found the 9 Dec batch "a bit AI-like"). Voice: Motor Meets, "we/us", casual, like a car person on their phone. Medium length: usually two short sentences.
- Emoji welcome: one or two per comment where they fit, not stacked. At most one exclamation mark per comment.
- Don't repeat their caption back to them, and don't give every comment the same shape (compliment, emoji, question).
- Before writing, read the last 15 comments in `comments-log.md` and don't reuse their openings or phrases.
- No compliments to "the team" and no sign-offs.
- The right tone, for example: "That Cosworth 😍" · "Proper turnout for a cold one" · "Mint. Which year is the Healey?"
- React to something specific in the post (a car, the weather, a guest, the food), or ask a genuine question.
- Only facts from the post or our database. No made-up claims.
- Never pretend to know something Sam wouldn't (Sam, 18 Dec 2026: "how would I know that car?!"). No "had no idea X lived with you", no inside knowledge of a venue, car or person beyond what the post shows.
- No generic filler that fits any post (Sam, 18 Dec: "3 is poor"): "hope it stays dry", "lovely shot", "great turnout". If there's nothing specific to say, pick a different post.
- At most ONE comment per batch mentions Motor Meets / motormeets.co.uk, and only where it fits naturally (e.g. "your Sunday meets are on Motor Meets").
- If we've featured that venue in a post recently (see posts-log.md), it's fine to say so.

## Output for Sam
Numbered list. For each: venue + one-line what the post is about + date, the post link, the comment in a quote block ready to copy. End with: "Like each post too, and reply to anyone who answers."

Append each pick to `comments-log.md` (date · handle · post URL · the comment text) and push.
