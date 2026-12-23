# 🔎 Competitor Mentions

Finds the pages on Google that mention your competitors ("Loom alternatives", "Loom vs Vidyard", "best
screen recorder", reviews, threads, videos) and tells you, for each link, what kind of page it is, whether
you can act on it, and what to do. Use it to find backlinks and places to get listed.

It only finds and sorts links. It never emails anyone or posts anything.

## ⚠️ Requires a Serper API key

Google results come from [serper.dev](https://serper.dev). Sign up (free credits at sign-up), copy your API
key, and save it once in your terminal:

```
mkdir -p ~/.config/side-quests && echo 'SERPER_API_KEY=paste-your-key' > ~/.config/side-quests/serper.env
```

Cost: 1 credit per 10 results, about 100 credits for a typical run. The key stays on your computer.

Also needs: Claude Code and Python 3.9+.

## Install and ask

```
/plugin marketplace add noorsy/side-quests
/plugin install competitor-mentions@side-quests
```

> find "loom alternatives" and "best screen recorder" pages I could get listed on. My product is example.com

> find every page that mentions Loom. My product is example.com

The first finds lists and comparisons to get added to. The second finds every page that names Loom: reviews,
tutorials, threads, videos and lists. It shows the searches and the credits they'll use before running them.

## What you get

`results.xlsx` and `results.csv` on your computer (no Google account needed), plus `trimmed.csv` with the
dropped links and why. See a [sample](examples/sample-output.csv).

**Tabs** group links by the search that found them, e.g. "Alternatives & vs pages" for `loom alternatives`,
"Best tools to X" for `best screen recorder`. Any kind of page can be on any tab; filter by Type.

**Columns** (in order):

| Column | Meaning |
|---|---|
| Priority | 1 = thread, video or recent page · 2 = older page · 3 = skip |
| Action | What to do, e.g. "Pitch the author to add us", "Submit our tool (form on page)", "Add our product, mark it an alternative", "Reply in the thread", "Skip" |
| Reachable | Yes or No: can you get your product onto this page? Yes = a named author to pitch, a curated list that takes submissions, a forum thread you can reply in, or a directory you can list yourself on (G2, Capterra). No = social media, videos, competitors' and product pages, and articles with no named author |
| Reason | Why it's reachable or why not, e.g. "Best-tools list on zapier.com by (author); named author, so reachable.", "Forum thread on reddit.com; no author to pitch, but anyone can reply, so reachable." or "Video on youtube.com; social media, store and code pages have no editor to pitch, so not reachable." |
| Type | What kind of page: alternatives list, vs page, best-tools list, review, article, thread, video, social post, directory, awesome list, competitor's own page, product page... |
| Page title | The page's title |
| URL | The link (clickable) |
| Site | The website it's on |
| Author | The author's name, if the page says who wrote it |
| Author link | The author's page on that site, if there is one |
| LinkedIn on page | A LinkedIn profile shown on the page (may be the company's) |
| Email on page | An email address shown on the page (may be the company's) |
| Competitors named | Which of your competitors the page mentions |
| Published / updated | The page's date, if it has one |
| Best Google rank | Its highest position in the searches |
| Searches it showed up in | Every search that found it |
| Page check | Did the page open? yes, read · loads, little text · blocked us (usually opens in a browser) · not checked (Reddit, YouTube, G2 block bots) · could not load |
| Source | Where the link came from (Google search) |
| Status | For you to track: starts as "Not started" |
| Notes | For you |

Dead pages (404, 410, or redirected to a home page) are left out and listed in `trimmed.csv`. Contacts are
only what the page shows; nothing is guessed.
