---
name: launch-video
description: Use when someone asks for a launch video, promo video, product video, announcement video or "a video for my landing page" for a software product that has a website. The Clapper plugin it needs installs with it.
---

# Launch video

A side quest: one sentence in, one 30 to 60 second launch video out. The video itself is made by
[Clapper Open Source](https://github.com/TryClapper/clapper). This skill settles the brief, says the price,
then hands over.

## 1. Check Clapper is there

Look in your available skills for `clapper:launch-video`.

If it is not there, say exactly this and stop:

> The video engine this needs is missing. It normally installs with this skill. In Claude Code, run this
> line, then ask me again:
>
> ```
> /plugin install clapper@side-quests
> ```

Make the video with Clapper or not at all. A video built another way (Remotion from scratch, screenshots
and ffmpeg, a slideshow) is a different product from the one this skill promises.

## 2. Settle the brief

The brief has two parts. Take each from what the person already said; ask only for what is missing, in
one message.

| Part | Choices | If they don't say |
|---|---|---|
| Website | the product's public address | ask; nothing can start without it |
| Length | 30 or 60 seconds | 30 seconds |

The video covers the whole product. If they ask for a video about one feature, tell them Clapper Open Source
makes whole-product videos only, and ask if they want that instead.

## 3. Say the price, get a yes

Before anything is made, tell the person, in one line:

- 30 seconds: about $4 to $5. 60 seconds: about $8 to $10.
- It is billed by Anthropic to their own Claude key, not by this skill.
- It takes a while, and they see the storyboard before anything is built.

Start only after they say yes.

## 4. Hand over

Invoke the `clapper:launch-video` skill with the brief (website, length) and follow it exactly
and in full from there. It owns the story, the look, the render and picking up a video that stopped part
way. If it says Clapper needs an internet connection, pass that on in its words and stop.

## 5. Finish

Give the person the path of the mp4 and one line on how to change it: ask for a fix in plain words and a
new numbered version is rendered; earlier versions are kept.
