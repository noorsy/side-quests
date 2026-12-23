# 🔎 Competitor Mentions

Finds every page that mentions a competitor or ranks for "best tools to X", and sorts them by what to do
next.

## What you get

A spreadsheet (or Google Sheet) with one tab per search group:

| Tab | What's in it |
|---|---|
| Alternatives & vs pages | "Loom alternatives" lists, "Loom vs Vidyard" comparisons, directory alternatives pages |
| Best tools to X | "best screen recorder for Chrome" style lists |
| Competitor mentions | every other page that names the competitor: reviews, threads, videos |
| Trimmed | what was dropped and why, so you can check it |

Each row has the page, its type, the competitors it names, its Google rank, any contact the page shows, a
priority, and an action: pitch the author, add your product on the directory, reply in the thread, comment
on the video, or skip.

## What it does

1. Settles the brief: your product, your competitors, the searches.
2. Says how many search credits it will use.
3. Searches Google, reads each page once, drops off-topic ones (a "loom" that's a weaving loom), and sorts
   the rest.
4. Spot-checks what it kept and dropped, fixes its rules, then builds the sheet.

It never emails anyone or posts anything. You decide.

## Install

```
/plugin marketplace add noorsy/side-quests
/plugin install competitor-mentions@side-quests
```

## Use it

> find every page that mentions Loom, my product is a free screen recorder at example.com

> find "loom alternatives" and "best screen recorder" pages I could get listed on

## What it needs

| Need | Why |
|---|---|
| Claude Code | It is a Claude Code skill |
| Python 3.9 or newer | The scripts that search, read and sort the pages |
| `openpyxl` | Writes the spreadsheet (`uv run --with openpyxl` works without installing it) |
| A [Serper](https://serper.dev) API key | Google search results. Your own key, kept on your computer |

### Your Serper key

Sign up at [serper.dev](https://serper.dev) (it gives free credits at sign-up) and copy your API key. Then, in
your own terminal:

```
mkdir -p ~/.config/side-quests && echo 'SERPER_API_KEY=paste-your-key' > ~/.config/side-quests/serper.env
```

Or set `SERPER_API_KEY` in your environment. The key stays on your computer: it isn't asked for in the
chat, printed, or written into the results.

## What it costs

1 Serper credit per page of 10 Google results. A typical run (20 searches, 5 pages each) uses about 100
credits. Reading and sorting the pages is free. This skill charges nothing.
