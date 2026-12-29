# 📝 Help Articles / How-to Guides

An app's address and a task in, one written article out, with a boxed and numbered screenshot for each step.

An open-source alternative to tools like Scribe, Tango and Guidde for step-by-step guides. You don't take a
single screenshot yourself: your agent opens the app, finds the steps, records them and writes the article,
on your own computer.

## What one looks like

Asked for "a how-to article on inviting a teammate", it writes this (shortened), with one picture per step:

> # How to invite a teammate
>
> ## Before you start
>
> - You need to be a workspace admin.
> - Have your teammate's email address ready.
>
> ## Steps
>
> 1. Click **Members** in the top menu.
> 2. Under **Invite a teammate**, enter their address in the **Their email** field.
> 3. Click **Send invite**.
>
> ## Result
>
> Your teammate gets an email with a link to join the workspace.

Each step's screenshot has a box around the thing to click and the step's number beside it.

## What it does

1. Asks once whether you have a spec, notes or a doc to use. If you do, the article picks up the why, who
   can do it, limits and what happens next from it.
2. Opens the app in a browser window on your computer. You log in yourself; it never asks for a password.
3. Finds the steps for the task and records them. At a button that would send, delete or buy something, it
   asks whether to press it or only point at it.
4. Writes the article from the recording, so it describes only what really happened on screen. Where it
   could not see something, it leaves an "Add:" line for you instead of guessing.
5. Saves a folder with `article.md` and one picture per step.

Five kinds: help article, how-to, changelog, release notes, training guide.

## Install

```
/plugin marketplace add noorsy/side-quests
/plugin install help-articles@side-quests
```

## Use it

> write a how-to article on inviting a teammate on app.mysite.com

> write a help article on exporting a report on app.mysite.com, use my spec at ~/docs/export-spec.md

> write release notes for the new bulk edit on app.mysite.com

Then change it in plain words:

> remove the box on step 2 and make the goal shorter

## What it needs

| Need | Why |
|---|---|
| Claude Code | It is a Claude Code skill |
| ffmpeg | The screenshots are cut from the recording with it |
| An account in the app | You log in yourself, in a browser window on your computer |

A button that sends, saves, deletes or buys is never pressed a second time for the recording: the article shows it
and points at it, and stops there if the next step needs it pressed. It works best on tasks you can show by
opening and clicking through pages.

The screenshots show your account as it is. For a public article, record from a test account.
