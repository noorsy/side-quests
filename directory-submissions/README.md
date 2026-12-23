# 🗂️ Directory Submissions

Lists your product on directories, AI-tool lists, review sites and launch sites. It comes with
**~190 directories we've already submitted to by hand**, so before it starts it tells you exactly which are
free and ready, which have a CAPTCHA or a password sign-up, which want a badge and which are paid. You say
no to what you don't want, it marks those "Skipped by you", and submits to the rest one by one in your
browser, recording every outcome in a shared sheet.

Free listings only. It never pays, never types a password and never solves a CAPTCHA: those come back to you.

## ⚠️ Requires

- **A browser Claude can drive**, e.g. the Claude in Chrome extension, signed in
  to your Google account (most directories offer "Sign in with Google"). Without it you still get the sorted
  list, and you submit yourself.
- **Your listing kit:** the product's details (made for you in step 1; you answer what your site doesn't say).
- Claude Code and Python 3.9+.
- Optional: a Google Sheets connector, to share the tracker as a Google Sheet.

## Install and ask

```
/plugin marketplace add noorsy/side-quests
/plugin install directory-submissions@side-quests
```

> submit example.com to AI and SaaS directories

> work through this directory list and submit my product: <link or CSV>

## How it works

1. **Prepares quietly.** Reads your website into a [listing kit](examples/listing-kit.md): every field
   directory forms ask for (taglines in 4 lengths, features, best for, pricing, logo and screenshots,
   company, founder, links). Picks the kinds you asked for from the
   [built-in list](references/directories.csv) (AI tools 55 · SaaS & startups 69 · launch sites 51 ·
   MCP & agents 8 · design 3 · developer lists 2), plus your own list if you give one.
2. **Asks you once, in one message:** the facts your site doesn't say, and what's ahead. For "AI and SaaS
   directories", for example:
   ```
   Ready: free, nothing needed from you                         74   I'll submit these
   Ready, one step for you afterwards (verify email, claim)       5   I'll submit these
   Bot check: I fill the form, you solve it and press Submit      5   include? (default yes)
   Password sign-up: you make the account                         5   include? (default yes)
   A step only you can do (phone, Stripe key, pull request)       6   include? (default no)
   Free only with their badge on your site                        6   include? (default no)
   Paid only                                                     17   include? (default no)
   Eligibility rules (EU only, open source only, makers only)     3   which fit?
   ```
3. **Applies your reply.** One reply answers everything; anything you don't mention uses the default.
   Every group that's a no is marked **Skipped by you** in the sheet. Then it runs to the end without
   asking again, unless a form needs a fact the kit doesn't have.
4. **Order.** Ready first, then the groups you kept.
5. **Submit.** The same steps on every site: open, match each field to the kit, fill, upload, untick paid
   extras, stop if a rule applies, submit, keep proof, update the sheet. If a site has changed since the
   list was made, it notes what's new.
6. **Follow up** (days later). Checks which listings went live and lists what's still waiting on you
   (verify an email, claim a listing).
7. **Report.** Live · Submitted · Needs you · Skipped by you · Skipped · Not done yet.

## What you get

`tracker.csv` on your computer and, with the Google Sheets connector, a shared Google Sheet updated after
every site. See a [sample](examples/sample-tracker.csv).

| Column | Meaning |
|---|---|
| Name | The directory |
| Submit URL | Where to submit |
| Type | AI tools · SaaS & startups · Launch sites · MCP & agents · Design · Developer lists (or from your own list) |
| Fit | For sites from your own list: High / Some / Low, how many of your categories and tags appear on the page |
| Authority | Domain rating, if your own list has it |
| Page | For sites from your own list: loads · dead (404) · redirects to the home page · blocked us · could not load |
| Cost | looks free · free + paid extras · looks paid only |
| Account | none seen · Google sign-in · GitHub sign-in · email + password · GitHub pull request |
| Bot check | none seen · reCAPTCHA · Turnstile · hCaptcha · maths question · Cloudflare challenge |
| Badge | Whether it asks for a badge or backlink on your site |
| Verdict | What the site needs, before starting: Ready · Person to submit (bot check, password sign-up, a step only you can do) · Person to decide (badge, paid only, launch day, eligibility) · for your own list: Check in the browser (why) · Skip (why) |
| Status | What happened: Not started · Submitted, in review · Queued for (date) · Live · Person to submit (why) · Person to decide (question) · Skipped by you (group) · Skip (why) · Not a fit (why) |
| Date | When it was submitted or checked |
| Listing URL | Your listing, once it's live |
| What you need to do | Anything left for you: verify an email, solve a CAPTCHA, claim the listing |
| Notes | Queue dates, what was declined (paid upgrades, newsletters) |
| Source | The built-in list (with the month it was checked) or your own file |

The built-in list was checked by hand in December 2026. Directories change their rules, so the real form
has the last word, and Status records what actually happened.
