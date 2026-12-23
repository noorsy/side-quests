---
name: product-walkthrough
description: Use when someone asks for a product walkthrough, product tour, guided tour, overview video or demo video of a whole web app, as opposed to a how-to for one task. Needs the Clapper plugin; says how to add it when it is missing.
---

# Product walkthrough

A side quest: an app's address in, one narrated tour of the product out. The recording, voice and film are
made by [Clapper Open Source](https://github.com/TryClapper/clapper), whose walkthroughs follow one task.
This skill turns "show the whole product" into one task Clapper can follow: a route of a few stops.

## 1. Check Clapper is there

Look in your available skills for `clapper:walkthrough-video`. Older installs name it
`clapper-walkthrough:walkthrough-video`; either one counts.

If it is not there, say exactly this and stop:

> This needs the Clapper plugin. In Claude Code, run these two lines, then ask me again:
>
> ```
> /plugin marketplace add TryClapper/clapper
> /plugin install clapper@clapper
> ```

Make the video with Clapper or not at all.

## 2. Plan the route

A tour is a route: 3 to 5 stops, in the order a new user would meet them, each one screen that shows one
thing the product does.

1. Get the app's address. Ask if you don't have it.
2. Get the stops. If the person named them, use theirs. If not, read the product's public site (home page,
   features, docs) and propose 3 to 5, then ask: "Is this the right tour, or should a stop change?"
3. Wait for their answer before opening the app.

Write each stop as a place plus what it shows:

| Stop | Shows |
|---|---|
| Dashboard | what you see when you log in |
| Scenarios | where a test is defined |
| Run results | what a finished run tells you |

## 3. A tour looks, it doesn't change things

The person's real account is on screen, so a tour only opens and looks.

- The route goes to each stop and opens what is already there.
- At a button that would create, send, invite, delete, buy or save, the video points at it. When Clapper
  asks "press it or only point at it", give the answer yourself: `point`. Press only a button the person
  told you to press.
- If a stop is empty in their account (no data yet), tell them and ask: skip the stop, or will they add
  sample data first.

## 4. Hand over

Invoke the walkthrough skill you found in step 1 and follow it exactly and in full: the voice, the login (the
person logs in themselves), finding the steps, recording, the script and the film are all its job.

Give it the tour as its one task, written as a single sentence in route order, for example:

> Tour the product: start on the Dashboard, open Scenarios and one scenario, then open Run results and one
> finished run. Look only; point at buttons that change anything.

When it asks for chapters, use one chapter per stop, titled with the stop's name.

## 5. Finish

Give the person the path of the mp4. Remind them in one line that the video shows their account as it is:
for a public video, record from a test account.
