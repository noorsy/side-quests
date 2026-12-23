# 🚀 Launch Video

One sentence in, one 30 to 60 second launch video out.

![A launch video: problems stack up, then the product's screens catch and fix them](https://raw.githubusercontent.com/TryClapper/clapper/main/media/pile.gif)

*A short style sample from Clapper, shown with a made-up product. Your video uses your own site's colours,
fonts, logo and story, with music and sound effects.*

## What it does

1. Checks that Clapper is installed, and tells you the two lines to add it if not.
2. Settles the brief: your website, the whole product or one feature, 30 or 60 seconds.
3. Tells you the price and waits for your yes.
4. Hands over to [Clapper Open Source](https://github.com/TryClapper/clapper), which writes the story, shows
   you the storyboard, and renders the mp4.

## Install

```
/plugin marketplace add noorsy/side-quests
/plugin install launch-video@side-quests

/plugin marketplace add TryClapper/clapper
/plugin install clapper@clapper
```

## Use it

> make a launch video for mysite.com

> make a 60 second launch video for mysite.com about the new export feature

## What it needs

| Need | Why |
|---|---|
| Claude Code | It is a Claude Code skill |
| The Clapper plugin | It makes the video |
| Node 20 or newer and ffmpeg | Clapper renders with them |
| An internet connection | Clapper fetches its video-making instructions each time |

## What it costs

About $4 to $5 for 30 seconds and $8 to $10 for 60 seconds, billed by Anthropic to your own Claude key.
This skill charges nothing.
