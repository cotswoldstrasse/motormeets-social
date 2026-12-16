# Instagram API for comment picks: one-off setup (Sam)

This lets the comment-picks job read venues' public posts with your PC off. It's read-only:
nothing can like, comment or post with it. About 15 minutes, once.

## 1. Instagram app (phone)
- Profile → Settings → **Account type and tools**: check @motormeetsuk is a **Business** (or Creator) account.
- Settings → **Accounts Centre**: check it's linked to the Motor Meets **Facebook Page**. (Metricool normally needs this already.)

## 2. developers.facebook.com (browser, signed in as you)
- **My Apps → Create app**. Name it "Motor Meets comments". Use case: **Other** → type **Business**.
- In the app, add the product **Instagram** → "API setup with Facebook login".
- Leave the app in **Development** mode. No app review is needed while only your own account uses it.

## 3. Meta Business Suite → Settings (business.facebook.com/settings) — for a token that doesn't expire
- **Users → System users → Add**: name "motormeets-comments", role **Employee**.
- **Assign assets**: the Motor Meets Facebook Page (and the Instagram account if listed), with view/read access only.
- **Generate new token**: pick the app "Motor Meets comments", expiry **Never**, and tick
  `instagram_basic`, `instagram_manage_insights`, `pages_read_engagement`, `pages_show_list`, `business_management`.
- Copy the token (it's only shown once).

## 4. The Instagram account id
- It's **17841427011432197** (@motormeetsuk; the job also finds it from the token if this is wrong).
- **`instagram_manage_insights` must be ticked** on the token: Instagram refuses to show other accounts' posts without it ("Application does not have permission").

## 5. GitHub (github.com/cotswoldstrasse/motormeets-social → Settings → Secrets and variables → Actions)
- New repository secret **IG_TOKEN** = the token from step 3.
- Repository secret **IG_USER_ID** = 17841427011432197.

Then tell Claude "done" in the thread. It does a test run and shows you the posts it found before the jobs are swapped.
