---
title: Week 3 Overview
description: What's happening in CS 213 during week 3
keywords: Announcements, Due Dates, Help
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Week 3 Overview for Winter 2027</h1>

<h2>Jan. 18 through Jan. 24</h2>



| Topics | |
| --- | --- |
| 1. Running local models | 6. Using a model router |
| 2. AI assisted and agentic coding | 7. Implementing RAG |
| <mark>3. Local inference in an app</mark> | 8. Fine-tuning a model |
| 4. Tool use: function calling, MCP | 9. Quantizing a model |
| 5. Preview of topics 6&ndash;9, midterm | 10. Current topics, term project |
|  | 11. Presentations, final |



<h2>Contents</h2>

[TOC]

## This Week's Learning Objectives

In week 1 you ran a local model and called it from a short Python program. This week you'll build local inference into a real app: handling a server that isn't running, streaming answers, getting structured output, and choosing between calling a local server and loading the model inside your own program.

<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 1em 1.5em; margin-bottom: 4.5em;">
  <div style="flex: 1 1 300px;">
    <p style="margin-top: 0;">By the end of this week you will:</p>
    <ul style="margin-bottom: 0;">
      <li>Know the main ways an app can use a local model.</li>
      <li>Handle the problems that come with local inference: slow first answers, missing models, and servers that aren't running.</li>
      <li>Enforce structured output with a JSON schema, instead of only asking for JSON as you did in CS 212.</li>
      <li>Stream responses, send requests at once, and measure performance.</li>
      <li>Port an app to a local model and compare local models on your own test set, in <a href="../Labs/Lab03-LocalInferenceApp/CS213-Lab03-LocalInferenceApp.html">Lab 3</a>.</li>
    </ul>
  </div>
  <figure style="position: relative; flex: 0 0 200px; width: 200px; margin: 0 auto;">
    <img src="../Images/Car_engine_under_open_hood.jpg" alt="A car engine under the open hood of a red car" width="200" style="display: block;">
    <figcaption style="position: absolute; top: 100%; left: 0; right: 0; text-align: center; font-size: small;">Photo: Christopher Ziemnowicz, <a href="https://commons.wikimedia.org/wiki/File:1969_AMC_Rebel_SST_customized_hardtop_in_red_and_black_with_343_V8_at_2017_AMO_meet_09of10.jpg">Wikimedia Commons</a>, <a href="https://creativecommons.org/publicdomain/zero/1.0/">CC0</a></figcaption>
  </figure>
</div>

This week's work supports these [course learning outcomes](../CS213_Syllabus.md#learning-outcomes):

- **Outcome 2:** Effectively use AI to write and test computer software.
- **Outcome 5:** Run small LLMs "locally" on a consumer grade computer and write software to use a local LLM.

## Announcements

- **No class Monday, Jan. 18**
   The college is closed for the Martin Luther King Jr. holiday. Our Tuesday and Thursday classes meet as usual.
- **Code reviews start this week**
   Review your lab partner's lab 2 by Tuesday.

## Discussion

Do you have any questions or comments about:

- Lab 2&mdash;agentic coding?
- The reading on integrating local inference?
- Anything else?

## Things to Do This Week

- Tuesday 1/19
  - Lab 2 code review for your lab partner.
  - Class: Integrating local inference into an app.
- Thursday 1/21
  - Lab 2 production version.
  - Class: Running a model inside your app.
- Saturday 1/23
  - Lab 3 beta version&mdash;when it's complete (bugs are OK), share a link to its GitHub repository with your lab partner on Discord.
- Sunday 1/24
  - Quiz 3 over this week's reading.
  - Start next week's reading.

## Reminders

### Getting Help

#### Office Hours

- I have drop-in office hours in person and on <a href="https://lanecc.zoom.us/j/8982554800" target="_blank">Zoom</a>:

  - M&ndash;Th, 4:00&ndash;4:50 in building 19, room 152 (my office) and on <a href="https://lanecc.zoom.us/j/8982554800" target="_blank">Zoom</a>.

  I'm available at other times too, just let me know when you'd like to meet.

#### Contacting Me

Don't hesitate to reach out if you have questions, would like help debugging code, or anything else!

- Email me: birdb@lanecc.edu
- DM me on Discord: <a href="https://discord.com/users/795803452869443586" target="_blank">@profbird</a>

#### Tutoring

There are tutors available in the CIT Lab, building 19, room 135, or <a href="https://www.lanecc.edu/get-support/academic-support/academic-and-tutoring-services" target="_blank">online</a>.

#### Discord

Ask questions in the class Discussion channel on Discord. <!-- TODO: add the link to the CS 213 Discussion channel -->  I'll answer questions pretty quickly on weekdays, often on Saturday and sometimes on Sunday. Other students will often help you too!

### Class Participation

- If you are an on-campus or online student who can join us during class time, then come to the classroom (building 19, room 126) or join us on Zoom. You'll find the link to the live class session in the **Zoom Pro** app in the Canvas course navigation menu.
- If you are an online student be sure to <u>watch the video recordings</u> of the in-class lectures. Access these in the **Zoom Pro** app in the Canvas course navigation menu.
- You will get the most out of this class if you can come or Zoom to class where you can get help with your lab assignments! You can also get help during office hours or from a tutor in the lab (in person or on Zoom).


---

<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming 2 Course Materials by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time>, are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 
