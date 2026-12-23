# 🔎 Competitor Mentions

Finds every page on Google that mentions a competitor or ranks for "best tools to X", and tells you what to
do with each one.

Give it your product and your competitors. You get back a spreadsheet of the pages where people already
compare, review and ask about tools like yours. These are the lists to get added to, the threads to reply in,
the videos to comment on and the authors to pitch.

**Use it to get backlinks.** Every page on the list already ranks on Google for your competitor's name or for
"best tools to X". Each one that adds you is a link from a page your buyers already find, which helps your
own site rank for the same searches.

## What it gives you

Files on your computer, no Google account needed:

- **`results.xlsx`**: the spreadsheet, one tab per search group. Opens in Excel, Numbers or LibreOffice, or
  import it into Google Sheets (File > Import). With the Google Drive connector, it's uploaded as a Google
  Sheet for you.
- **`results.csv`**: every kept link in one file, with a Tab column. Needs nothing installed to make or open.
- **`trimmed.csv`**: the links that were dropped, and why.

In the spreadsheet every link is clickable (the page, the author, LinkedIn, email), each tab has filters so you can sort by
priority or action, and dead pages (404, 410, or redirected to a home page) are already taken out.

The tabs:

| Tab | What's in it |
|---|---|
| **Read me** | What each tab and column means, and how the list was made |
| **Alternatives & vs pages** | "Loom alternatives" lists, "Loom vs Vidyard" comparisons, alternatives pages on directories like G2 and Capterra |
| **Best tools to X** | "Best screen recorder for Chrome" style lists, even ones that don't name your competitor |
| **Competitor mentions** | Every other page that names the competitor: reviews, pricing write-ups, threads, videos |
| **Trimmed (spot-check)** | What was dropped and why, so you can check nothing good was thrown away |

The tab names come from your searches, so you can change them.

### What a row looks like

Each page gets a type, a priority and an action:

| Priority | Action | Type | Page |
|---|---|---|---|
| 1 | Reply in the thread (as yourself, helpful first) | Thread / Q&A | "Loom Alternative / Video Sales" on reddit.com/r/sales |
| 1 | Add our product, mark it an alternative | Directory / review site | "Loom vs Screencastify" on softwareadvice.com |
| 1 | Comment, or pitch the creator for a review | Video | "Loom: A-Sync Communication Tool - Review" on youtube.com |
| 2 | Find a contact, then pitch | Review | "Loom Review: Pros, Cons, Features, and Pricing" on thedigitalprojectmanager.com |
| 3 | Skip (won't list a competitor) | Competitor's own page | loom.com/pricing |

**See a sample:** [`examples/sample-output.csv`](examples/sample-output.csv) has 21 real rows from a run for a
screen recorder up against Loom (one row from each kind of page, all tabs in one file). The author, LinkedIn
and email columns are left blank in the sample to keep people's details out of a public repo; your own run
fills them in wherever the page shows them.

### The columns

| Column | What it tells you |
|---|---|
| Priority | 1 = recent and there's a way in (or it's a thread or video). 2 = older, or no contact yet. 3 = skip |
| Action | What to do: pitch the author, add your product on the directory, reply in the thread, comment on the video, submit through the site's form, or skip |
| Reachable | Whether there's a way in: a named author, a contact page, a submit form, a thread to reply in, a video to comment on, a directory to list yourself on, or "not yet" |
| Reason | One line on why the page is worth it, e.g. "Alternatives list on supercut.ai by (author's name); named author, so reachable. Names Loom, Tella, Screen Studio, Zight." |
| Type | Alternatives list, vs page, best-tools list, review, thread, video, directory, social post, competitor's own page... |
| Page title, URL, Site | The page itself |
| Author, Author link | Taken from the page's own data, when it has it |
| LinkedIn on page, Email on page | Only what the page shows. These may be the company's, not the author's. A blank means nothing was found; nothing is guessed |
| Competitors named | Which of your competitors the page mentions |
| Published / updated | The date on the page, when it has one |
| Best Google rank, Searches it showed up in | How high it ranks and for which searches. A page that shows up for many searches is worth more |
| Page check | Whether the page loads: "yes, read"; "blocked us (HTTP 403)", which usually still opens in a browser; "not checked" for Reddit, YouTube, G2 and other sites that block bots, judged from Google's title and snippet instead; or "could not load" with the reason |
| Status, Notes | Empty, for you to track your outreach |

## What you can do with it

The skill finds and sorts the pages. What you do with them is up to you; here is what the list is good for.

| Goal | How the list helps |
|---|---|
| **Get added to "best X" and "alternatives" lists** | Each listicle has an author or a contact page. Pitch them to add your product. Lists updated in the last year come first, because their authors still maintain them |
| **Get reviewed** | Review pages and YouTube reviews of your competitor are written by people who already review tools like yours. Offer them early access or a walkthrough |
| **Get into "X vs Y" comparisons** | Comparison authors often add a third option or write a new "X vs your product" page |
| **Get listed on directories** | G2, Capterra, Software Advice, AlternativeTo and similar pages are marked "Add our product, mark it an alternative": list your product there and link it to the competitor |
| **Join the conversation** | Reddit, Quora and Indie Hackers threads where people ask "what should I use instead of X?" Reply as yourself, help first, and mention your product only where it fits |
| **Work with creators** | Videos and LinkedIn posts about your competitor show who makes content for your buyers: comment, or pitch them for a review or a sponsored video |
| **Earn backlinks (SEO)** | Every page that adds you is a link from a page that already ranks for your competitor's name |
| **Write your own pages** | The searches and titles show what people look for ("loom alternative for teachers", "free loom alternative mac"). Write your own alternatives and vs pages for those |
| **Study the market** | "Competitors named" shows who gets listed next to whom, and how often. "Best Google rank" shows which pages your buyers actually see |
| **Track it over time** | Re-run it every month or so to find new pages and see whether the lists you pitched now include you |

Claude can draft the pitch for each author or the reply for each thread from the sheet, but it never sends or
posts anything: you read, edit and send.

## How to use it

### 1. Install

In Claude Code:

```
/plugin marketplace add noorsy/side-quests
/plugin install competitor-mentions@side-quests
```

### 2. Add your Serper key (once)

Google results come from [Serper](https://serper.dev), with your own key. Sign up there (it gives free
credits at sign-up) and copy your API key. Then, in your own terminal:

```
mkdir -p ~/.config/side-quests && echo 'SERPER_API_KEY=paste-your-key' > ~/.config/side-quests/serper.env
```

Or set `SERPER_API_KEY` in your environment. The key stays on your computer: the skill never asks for it in
the chat, never prints it and never writes it into the results.

### 3. Ask

> find every page that mentions Loom. My product is a free screen recorder at example.com

> find "loom alternatives" and "best screen recorder" pages I could get listed on

> where are Vidyard and Tella mentioned? My product is example.com

### 4. What happens next

1. **It settles the brief.** It asks only for what you didn't say: your product in one line, your domain,
   your competitors, and the words a page about your kind of product would use.
2. **It proposes the searches** (for example `"loom" -site:loom.com`, `loom alternatives`,
   `loom vs vidyard`, `best tools to record your screen`) and says how many Serper credits they'll use. If a
   run is over about 100 credits, it waits for your yes.
3. **It searches, reads and sorts.** It opens each page once, drops dead links and off-topic pages (a
   "loom" that's a weaving loom, a job post) and gives each remaining page a type, priority and action.
4. **It checks its own work.** Before building the sheet, it looks at what it kept and dropped, fixes its
   rules if something is wrong, and re-sorts without new searches.
5. **It hands you the sheet,** with counts per tab, the credits used, and what it couldn't read.

It never emails anyone or posts anything. What to do with the list is up to you.

### 5. Re-run or widen it

Everything is kept in a work folder (`~/serp-work/<topic>-<date>/` by default), including `brief.json`
with your searches. Ask for more searches or another competitor, and it adds only the new pages to your
sheet.

## What it needs

| Need | Why |
|---|---|
| Claude Code | It is a Claude Code skill |
| Python 3.9 or newer | The scripts that search, read and sort the pages |
| `openpyxl` (optional) | Writes the `.xlsx` (`uv run --with openpyxl` works without installing it). Without it you still get the CSVs |
| A [Serper](https://serper.dev) API key | Google search results, from your own account |

## What it costs

1 Serper credit per page of 10 Google results. A typical run (20 searches, 5 pages each) uses about 100
credits. Reading and sorting the pages is free. This skill charges nothing.

## What's in this folder

| File | What it is |
|---|---|
| `SKILL.md` | The instructions your agent follows |
| `scripts/serp.py` | Runs the Google searches through Serper |
| `scripts/fetch.py` | Opens each page once and pulls out the title, author, date, contacts and competitor names |
| `scripts/classify.py` | Drops off-topic pages and gives the rest a type, priority and action |
| `scripts/build_xlsx.py` | Builds the spreadsheet |
| `examples/brief.json` | An example brief (a screen recorder up against Loom) to copy and change |
| `examples/sample-output.csv` | 21 sample rows from a real run, contacts left blank |
| `references/agent-research-prompt.md` | A prompt for a research agent that finds pages Google search misses |
