<a name="top"></a>
<h1 align="center">
  <img src="docs/banner.svg" width="100%" alt="Side Quests. Hand your agent the jobs you'd rather not do.">
</h1>

<div align="center">

Hi, I'm Noor 👋 Throughout my product management and entrepreneurial journey I kept running into the same obstacles. Each time, I built a ready-made skill for Claude Code to get past it. They're collected here so you can use them too, across launching, marketing, growth and prediction.

**Free and open source.** One line to install, one sentence to use.

[🚀 Run one now](#-run-one-now) · [📂 All side quests](#-browse-all-side-quests) · [📦 Apps](#-apps) · [➕ Add your own](#-add-a-side-quest)

<!-- Keep these links. Translations will automatically update with the README. -->
<a href="https://zdoc.app/de/noorsy/side-quests">Deutsch</a> | 
<a href="https://zdoc.app/es/noorsy/side-quests">Español</a> | 
<a href="https://zdoc.app/fr/noorsy/side-quests">Français</a> | 
<a href="https://zdoc.app/ja/noorsy/side-quests">日本語</a> | 
<a href="https://zdoc.app/ko/noorsy/side-quests">한국어</a> | 
<a href="https://zdoc.app/pt/noorsy/side-quests">Português</a> | 
<a href="https://zdoc.app/ru/noorsy/side-quests">Русский</a> | 
<a href="https://zdoc.app/zh/noorsy/side-quests">中文</a>

</div>

## Featured side quests

<table>
  <tr>
    <td align="center" width="33%" valign="top">
      <a href="launch-video/"><img src="https://raw.githubusercontent.com/TryClapper/clapper/main/media/pile.gif" alt="A launch video: problems stack up, then the product clears them"></a><br>
      <a href="launch-video/"><sub><b>Launch Video</b></sub></a>
    </td>
    <td align="center" width="33%" valign="top">
      <a href="product-walkthrough/"><img src="https://raw.githubusercontent.com/TryClapper/clapper/main/media/walkthrough.gif" alt="A narrated walkthrough of a web app with zooms, click marks and captions"></a><br>
      <a href="product-walkthrough/"><sub><b>Product Walkthrough / Tutorials</b></sub></a>
    </td>
    <td align="center" width="33%" valign="top">
      <a href="https://github.com/noorsy/foresight"><img src="docs/foresight-card.svg" alt="Foresight scores each record with a chance, a band and the main reasons"></a><br>
      <a href="https://github.com/noorsy/foresight"><sub><b>Foresight</b></sub></a>
    </td>
  </tr>
</table>

## 🚀 Run one now

In Claude Code, add the collection, then install the side quest you want:

```
/plugin marketplace add noorsy/side-quests
/plugin install launch-video@side-quests
```

Then ask it: *"make a launch video for mysite.com"*

That is the whole setup. Anything a side quest depends on is installed with it.

Prefer the [skills](https://www.skills.sh) installer? This adds the side quests kept in this repo:

```
npx skills add noorsy/side-quests
```

The video and article ones also need the Clapper plugin, which this route doesn't install. They tell you how to add it.

## 📂 Browse all side quests

### 🎬 Show your product

*Videos and articles that explain what you built, for a launch, a demo, a help page or a new teammate.*

*   [🚀 Launch Video](launch-video/) - A skill that turns your product's website into a 30 to 60 second launch video. For example, give it your site's address, and it reads the site, writes a hook, problem, fix story, and builds animated scenes in your own colours, fonts and logo, with music and sound effects. Use it for your product launch, your launch posts and your home page<br><img src="https://img.shields.io/badge/product_launch-475569?style=for-the-badge" alt="product launch"> <img src="https://img.shields.io/badge/product_hunt_launch_demo-475569?style=for-the-badge" alt="product hunt launch demo"> <img src="https://img.shields.io/badge/post_launch-475569?style=for-the-badge" alt="post launch">
*   [🧭 Product Walkthrough / Tutorials](product-walkthrough/) - A skill that records your web app and turns it into a narrated video: a walkthrough of the whole product, or a tutorial for one task. For example, give it your app's address and "how to invite a teammate", log in yourself, and it finds the steps, records them and adds the voice, zooms, click marks, captions and chapters. Use the videos for onboarding, help docs and demos<br><img src="https://img.shields.io/badge/onboarding-475569?style=for-the-badge" alt="onboarding"> <img src="https://img.shields.io/badge/help_docs-475569?style=for-the-badge" alt="help docs"> <img src="https://img.shields.io/badge/demos-475569?style=for-the-badge" alt="demos"> <img src="https://img.shields.io/badge/post_launch-475569?style=for-the-badge" alt="post launch"><br><img src="https://img.shields.io/badge/Alternative_to-11131a?style=for-the-badge" alt="Alternative to"> <img src="https://img.shields.io/badge/Clueso-f2c14e?style=for-the-badge&labelColor=f2c14e&color=f2c14e" alt="Clueso"> <img src="https://img.shields.io/badge/Guidde-f2c14e?style=for-the-badge&labelColor=f2c14e&color=f2c14e" alt="Guidde"> <img src="https://img.shields.io/badge/Supademo-f2c14e?style=for-the-badge&labelColor=f2c14e&color=f2c14e" alt="Supademo"> <img src="https://img.shields.io/badge/Arcade-f2c14e?style=for-the-badge&labelColor=f2c14e&color=f2c14e" alt="Arcade"> <img src="https://img.shields.io/badge/Trupeer-f2c14e?style=for-the-badge&labelColor=f2c14e&color=f2c14e" alt="Trupeer">
*   [📝 Help Articles / How-to Guides](help-articles/) - A skill that writes a help article, how-to, changelog, release notes or training guide for a task in your web app, with a boxed and numbered screenshot for each step. For example, give it your app's address and "how to invite a teammate", log in yourself, and it finds the steps, records them and writes the article from what really happened on screen. Hand it a spec or notes and it adds the why, the limits and what happens next. Use the articles for your help center, onboarding and release notes<br><img src="https://img.shields.io/badge/help_center-475569?style=for-the-badge" alt="help center"> <img src="https://img.shields.io/badge/documentation-475569?style=for-the-badge" alt="documentation"> <img src="https://img.shields.io/badge/onboarding-475569?style=for-the-badge" alt="onboarding"> <img src="https://img.shields.io/badge/release_notes-475569?style=for-the-badge" alt="release notes"> <img src="https://img.shields.io/badge/post_launch-475569?style=for-the-badge" alt="post launch"><br><img src="https://img.shields.io/badge/Alternative_to-11131a?style=for-the-badge" alt="Alternative to"> <img src="https://img.shields.io/badge/Scribe-f2c14e?style=for-the-badge&labelColor=f2c14e&color=f2c14e" alt="Scribe"> <img src="https://img.shields.io/badge/Tango-f2c14e?style=for-the-badge&labelColor=f2c14e&color=f2c14e" alt="Tango"> <img src="https://img.shields.io/badge/Guidde-f2c14e?style=for-the-badge&labelColor=f2c14e&color=f2c14e" alt="Guidde">
*   [🎙️ Polish Recording](https://github.com/noorsy/polish-recording) - A skill that turns a screen recording with your voice into a polished video, on your own machine. For example, say "polish ~/Desktop/demo.mov", and it cuts the ums and dead air, tidies your own words, says them again in a clear voice in time with your clicks, zooms where a click changes a small part of the screen, and puts your app on a clean frame. Nothing is uploaded: the transcript and the voice run locally. Use it for demos, product updates and tutorials you record yourself. English only, recordings up to 15 minutes<br><img src="https://img.shields.io/badge/demos-475569?style=for-the-badge" alt="demos"> <img src="https://img.shields.io/badge/tutorials-475569?style=for-the-badge" alt="tutorials"> <img src="https://img.shields.io/badge/product_updates-475569?style=for-the-badge" alt="product updates"> <img src="https://img.shields.io/badge/runs_locally-475569?style=for-the-badge" alt="runs locally"> <img src="https://img.shields.io/badge/post_launch-475569?style=for-the-badge" alt="post launch">

### 📣 Get discovered

*Find where people already look for tools like yours, and get in front of them.*

*   [🔎 Competitor Mentions](competitor-mentions/) - A skill that finds every page that mentions a competitor or ranks for "best tools to X", and sorts them by what to do next. For example, tell it your product and "Loom", and it searches Google, reads each page, drops the off-topic ones, and gives you a sheet: alternatives lists to get added to, threads to reply in, videos to comment on, authors to pitch. Use it to get backlinks, reviews and listings. Needs your own [Serper](https://serper.dev) key<br><img src="https://img.shields.io/badge/post_launch-475569?style=for-the-badge" alt="post launch"> <img src="https://img.shields.io/badge/outreach-475569?style=for-the-badge" alt="outreach"> <img src="https://img.shields.io/badge/backlinks-475569?style=for-the-badge" alt="backlinks">
*   [🗂️ Directory Submissions](directory-submissions/) - A skill that lists your product on directories, review sites and lists. It makes a listing kit from your site, checks each directory first (free or paid, sign-in, CAPTCHA, badge), submits one by one in your browser, and records every outcome in a shared sheet. Free listings only; passwords and CAPTCHAs come back to you<br><img src="https://img.shields.io/badge/post_launch-475569?style=for-the-badge" alt="post launch"> <img src="https://img.shields.io/badge/listings-475569?style=for-the-badge" alt="listings"> <img src="https://img.shields.io/badge/backlinks-475569?style=for-the-badge" alt="backlinks">
*   💬 Reddit Replies - Finds threads where people ask for what you built, and drafts a helpful reply in your own voice. *Coming soon*<br><img src="https://img.shields.io/badge/post_launch-475569?style=for-the-badge" alt="post launch"> <img src="https://img.shields.io/badge/community-475569?style=for-the-badge" alt="community">

### 🔮 Prediction Models

*Learn from your own past data to predict what happens next, so you know where your time should go.*

*   [🎯 Foresight](https://github.com/noorsy/foresight) - A skill you give past records to, so it can learn from them and predict the outcome for new records, using the patterns and attributes that gave the best results in the past. For example, give it last year's accounts with who paid and who didn't, and it tells you how likely each new account is to pay. You can then send the accounts most likely to pay to your best agents, and use a different strategy for each group. It also shows which valuable accounts are worth going deeper into, and why<br><img src="https://img.shields.io/badge/intelligence-475569?style=for-the-badge" alt="intelligence"> <img src="https://img.shields.io/badge/prediction-475569?style=for-the-badge" alt="prediction"> <img src="https://img.shields.io/badge/account_penetration-475569?style=for-the-badge" alt="account penetration"> <img src="https://img.shields.io/badge/collections-475569?style=for-the-badge" alt="collections"> <img src="https://img.shields.io/badge/sales-475569?style=for-the-badge" alt="sales"> <img src="https://img.shields.io/badge/churn-475569?style=for-the-badge" alt="churn">

## 📦 Apps

*Full open-source apps you run yourself, not skills. Each lives in its own repo.*

*   [🌐 Clapper Browser](https://github.com/TryClapper/clapper-browser) - Open-source cloud browsers for AI agents, on your own machines. It runs many real Chrome browsers on one server, each in its own locked-down container, behind one small API. Your agent connects with Playwright as it would to a local Chrome. When it hits a sign-in, a one-time code or a CAPTCHA, a person gets a live view link, finishes it in their own tab, and the agent carries on. No per-minute bill, and no browser data leaves your machines. Use it for automated screen recordings of your product, automated testing and QA, and AI agents that work inside web apps<br><img src="https://img.shields.io/badge/ai_agents-475569?style=for-the-badge" alt="ai agents"> <img src="https://img.shields.io/badge/browser_automation-475569?style=for-the-badge" alt="browser automation"> <img src="https://img.shields.io/badge/screen_recording-475569?style=for-the-badge" alt="screen recording"> <img src="https://img.shields.io/badge/testing_and_QA-475569?style=for-the-badge" alt="testing and QA"> <img src="https://img.shields.io/badge/self_hosted-475569?style=for-the-badge" alt="self hosted"><br><img src="https://img.shields.io/badge/Alternative_to-11131a?style=for-the-badge" alt="Alternative to"> <img src="https://img.shields.io/badge/Browserbase-f2c14e?style=for-the-badge&labelColor=f2c14e&color=f2c14e" alt="Browserbase"> <img src="https://img.shields.io/badge/Steel-f2c14e?style=for-the-badge&labelColor=f2c14e&color=f2c14e" alt="Steel"> <img src="https://img.shields.io/badge/Browser_Use-f2c14e?style=for-the-badge&labelColor=f2c14e&color=f2c14e" alt="Browser Use"> <img src="https://img.shields.io/badge/Kernel-f2c14e?style=for-the-badge&labelColor=f2c14e&color=f2c14e" alt="Kernel">

## 🧩 What a side quest is

A side quest is a small skill with one job and one result. Each has its own folder with:

| File | What it is |
|---|---|
| `SKILL.md` | The instructions your agent follows |
| `README.md` | What you get, what it needs, how to ask |
| `.claude-plugin/plugin.json` | What makes it installable on its own |

Some side quests are thin on purpose: they settle the brief with you, then hand the heavy work to a full
app, which is installed for you.

## ➕ Add a side quest

Got an idea for a side quest? Open an issue and say what you'd type and what you'd want back. It can be
about anything, not only video.

## 📄 License

[MIT](LICENSE). Clapper Open Source, Foresight and Polish Recording have their own licences in their own repos.

<p align="right"><a href="#top">Back to top ↑</a></p>
