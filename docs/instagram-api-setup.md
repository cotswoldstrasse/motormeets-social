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

## 4. Find the Instagram account id
- Open developers.facebook.com/tools/explorer, paste the token into "Access token", and run
  `me/accounts?fields=name,instagram_business_account`
- The `instagram_business_account` → `id` next to Motor Meets is the id (a long number starting 1784…).

## 5. GitHub (github.com/cotswoldstrasse/motormeets-social → Settings → Secrets and variables → Actions)
- New repository secret **IG_TOKEN** = the token from step 3.
- New repository secret **IG_USER_ID** = the id from step 4.

Then tell Claude "done" in the thread. It does a test run and shows you the posts it found before the jobs are swapped.
