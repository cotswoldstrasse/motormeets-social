# Comment picks (for Sam to paste)

Sam wants a few posts from venues/organisers to comment on as @motormeetsuk. **You never post, like or comment yourself.** You find the posts and write the comments; Sam copies and pastes them.

## Finding posts
- Use the built-in browser (instagram.com, not signed in is fine). Open a profile, `find` "/p/" for post links, open a post, and read its caption with JS: `document.querySelector('meta[property="og:description"]').content` (gives likes, date and full caption). Don't call Instagram's API endpoints.
- Venues to check: the known-good handles in PLAYBOOK.md, plus `instagram_url` of venues with published events in the next 7 days (Supabase). Prefer smaller venues/clubs (under ~20k followers) and posts from the last 2 days.
- Skip: posts already in `comments-log.md`, anything sad/serious (closures, deaths, accidents), giveaways, pure adverts for unrelated products, posts with comments turned off, and venues commented on in the last 7 days.
- Aim for 5 picks across different venues/regions. Don't use Oxford/Oxfordshire venues more than once a week.

## Writing the comments
Sam (9 Dec 2026): the comments "feel a bit AI-like". They must read like a real car person typing on their phone, not a brand.
- Voice: Motor Meets, "we/us" only when it's natural. Most comments are just a reaction, like a mate would leave.
- Short. Often 3–10 words. Never more than one sentence plus a short question. Vary the length and shape across the batch: no two comments should start the same way or follow the same pattern.
- React to one specific thing you can see or read: the car, the colour, the reg, the weather, the turnout, the food. Name it plainly ("That Lancia on the left 😍", "Proper turnout for December").
- Plain British car-person words are fine: proper, cracking, mint, tidy, gorgeous, lush. Don't overdo it.
- At most one emoji per comment, and leave it off about half the time. No hashtags.
- **Never** use: "What a…!", "Love this!", "Absolutely stunning", "Such a great…", "Can't wait to see…", "Looks amazing", "Fantastic", "Incredible", "vibes", "Keep up the great work", "Great to see…", "a real treat", "Bravo", em dashes, semicolons, or an exclamation mark on every comment (one per batch at most). No summary of the post back to them, no sign-off, no compliments to the "team".
- A question only if you'd genuinely want the answer ("Is that the same Escort from last month?"), and not on every comment. At most 2 questions per batch.
- Only facts from the post or our database. No made-up claims.
- At most ONE comment per batch mentions Motor Meets / motormeets.co.uk, and only where it fits naturally (e.g. "your Sunday meets are on Motor Meets").
- Before handing over, read each comment and ask: would a 40-year-old car enthusiast actually type this? If it sounds like a press release or a chatbot, rewrite it shorter.

Examples of the right tone: "That Cosworth 😍" · "Proper turnout for a cold one" · "Is the café open on the Sunday too?" · "Mint. Which year is the Healey?" · "Gutted we missed this one"

## Output for Sam
Numbered list. For each: venue + one-line what the post is about + date, the post link, the comment in a quote block ready to copy. End with: "Like each post too, and reply to anyone who answers."

Append each pick to `comments-log.md` (date · handle · post URL · the comment text, so later runs don't repeat themselves) and push. Before writing, read the last 15 logged comments and don't reuse their openings or phrases.
