---
name: help-articles
description: Use when someone asks for a written help article, how-to guide, step-by-step doc, changelog, release notes or training guide for a task in a web app, with screenshots. The Clapper plugin it needs installs with it.
---

# Help articles / how-to guides

A side quest: an app's address and a task in, one written article out, with a screenshot for each step. The
steps are found and recorded in a browser on the person's own computer, and the article is written from that
recording, by [Clapper Open Source](https://github.com/TryClapper/clapper). This skill makes sure Clapper is
there, gets what it needs to start, and hands over.

## 1. Check Clapper is there

Look in your available skills for `clapper:article`.

If it is not there, say exactly this and stop:

> The article writer this needs is missing or out of date. It normally installs with this skill. In Claude
> Code, run this line, then ask me again:
>
> ```
> /plugin install clapper@side-quests
> ```
>
> If Clapper is already installed, update it from the `/plugin` menu: articles need version 0.4.0 or newer.

Write the article with Clapper or not at all.

## 2. Know what to write

You need three things. Take each from the person's request when it is there, and ask only for what is
missing, in one message:

- **The app's address**, or the folder of a walkthrough already made with Clapper.
- **The task**, in a few plain words: "invite a teammate", "export a report".
- **The kind of article.** There are five: help article, how-to, changelog, release notes, training guide.
  If they didn't say, use how-to and don't ask.

If the person gave a spec, notes or a doc, pass it on as they gave it. Clapper's skill asks about one when
none was given; don't ask a second time.

## 3. Hand over

Invoke `clapper:article` and follow it exactly and in full: its first message, the login (the person logs
in themselves), finding the steps, recording, the screenshots and the writing are all its job. Let it ask
its own press-or-point questions.

## 4. Finish

Give the person the path of the article folder: `article.md` and one numbered picture per step. Tell them
in one line that the screenshots show their account as it is: for a public article, record from a test
account. To change it, they can ask in plain words ("remove the box on step 2", "make the goal shorter").
