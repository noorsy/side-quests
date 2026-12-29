# 🧭 Product Walkthrough / Tutorials

An app's address in, one narrated video out: a walkthrough of the whole product, or a tutorial for one task.

An open-source alternative to tools like Clueso for product videos and tutorials. You don't record anything
yourself: your agent opens the app, finds the steps and records them, on your own computer.

## What one looks like

Inviting a teammate in [RubricHQ](https://rubrichq.io) (0:31): title card, the steps with zooms, click marks
and captions, and the voice in time with each click. This one is a tutorial for one task. A product walkthrough looks the same, but follows
a route of several stops. Click to watch it with sound.

[![Watch the RubricHQ walkthrough: Settings, Teams, type the teammate's email, Send invite](https://raw.githubusercontent.com/TryClapper/clapper/main/media/walkthrough.gif)](https://tryclapper.co/examples/rubrichq-invite.mp4)

## What it does

**A tutorial** shows one task, such as "how to invite a teammate". You name the task and it goes straight to
recording.

**A product walkthrough** shows the whole product. For that, this skill first plans a route:

1. Plans the route: 3 to 5 stops, in the order a new user meets them. If you don't name the stops, it
   reads your public site, proposes them, and waits for your yes.
2. Keeps your account safe: the tour opens and looks. At a button that would create, send or delete
   something, the video points at it and does not press it.
3. Opens the app, lets you log in yourself, records the route and makes the film with one chapter per
   stop.

## Install

```
/plugin marketplace add noorsy/side-quests
/plugin install product-walkthrough@side-quests
```

## Use it

> make a product walkthrough of app.mysite.com

> make a tutorial for inviting a teammate on app.mysite.com

> make a product tour of app.mysite.com: the dashboard, then scenarios, then run results

## What it needs

| Need | Why |
|---|---|
| Claude Code | It is a Claude Code skill |
| Node 20 or newer and ffmpeg | The video is rendered with them |
| An account in the app | You log in yourself, in a browser window on your computer |

A button that sends, saves, deletes or buys is never pressed a second time for the recording: the video shows it
and points at it, and stops there if the next step needs it pressed. It works best on tasks you can show by
opening and clicking through pages.

The video shows your account as it is. For a public video, record from a test account.
