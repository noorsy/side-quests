# 🧭 Product Walkthrough

An app's address in, one narrated tour of the product out.

[![A narrated walkthrough of a web app with zooms, click marks and captions](https://raw.githubusercontent.com/TryClapper/clapper/main/media/walkthrough.gif)](https://tryclapper.co/examples/rubrichq-invite.mp4)

*A Clapper walkthrough of one task in RubricHQ. A product walkthrough looks the same, but follows a route
of several stops. Click to watch with sound.*

## What it does

Clapper's walkthroughs follow one task, such as "invite a teammate". A product tour is wider than that.
This skill turns "show the whole product" into one route Clapper can follow.

1. Checks that Clapper is installed, and tells you the two lines to add it if not.
2. Plans the route: 3 to 5 stops, in the order a new user meets them. If you don't name the stops, it
   reads your public site, proposes them, and waits for your yes.
3. Keeps your account safe: the tour opens and looks. At a button that would create, send or delete
   something, the video points at it and does not press it.
4. Hands over to [Clapper Open Source](https://github.com/TryClapper/clapper), which opens the app, lets you
   log in yourself, records the route and makes the film with one chapter per stop.

## Install

```
/plugin marketplace add noorsy/side-quests
/plugin install product-walkthrough@side-quests

/plugin marketplace add TryClapper/clapper
/plugin install clapper@clapper
```

## Use it

> make a product walkthrough of app.mysite.com

> make a product tour of app.mysite.com: the dashboard, then scenarios, then run results

## What it needs

| Need | Why |
|---|---|
| Claude Code | It is a Claude Code skill |
| The Clapper plugin | It records, voices and makes the video |
| Node 20 or newer and ffmpeg | Clapper renders with them |
| An account in the app | You log in yourself, in a browser window on your computer |

The video shows your account as it is. For a public video, record from a test account.
