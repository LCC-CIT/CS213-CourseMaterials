---
title: Week 6 Overview
description: What's happening in CS 213 during week 6
keywords: Announcements, Due Dates, Help
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Week 6 Overview for Winter 2027</h1>

<h2>Feb. 8 through Feb. 14</h2>



| Topics | |
| --- | --- |
| 1. Running local models | <mark>6. Using a model router</mark> |
| 2. AI assisted and agentic coding | 7. Implementing RAG |
| 3. Local inference in an app | 8. Fine-tuning a model |
| 4. Tool use: function calling, MCP | 9. Quantizing a model |
| 5. Preview of topics 6&ndash;9, midterm | 10. Current topics, term project |
|  | 11. Presentations, final |



<h2>Contents</h2>

[TOC]

## This Week's Learning Objectives

Different models are good at different things, and they cost different amounts. A *model router* sends each request to the model that fits it best: a small local model for an easy or private request, a large cloud model for a hard one. This week you'll learn how routers decide, and build one.

<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 1em 1.5em; margin-bottom: 4.5em;">
  <div style="flex: 1 1 300px;">
    <p style="margin-top: 0;">By the end of this week you will:</p>
    <ul style="margin-bottom: 0;">
      <li>Explain why an app might use more than one model.</li>
      <li>Compare ways a router can choose a model: rules, a classifier, or another LLM.</li>
      <li>Use a routing library or service, and add fallbacks for failed requests.</li>
      <li>Build a router that chooses between a local and a cloud model in <a href="../Labs/Lab05-ModelRouter/CS213-Lab05-ModelRouter.html">Lab 5</a>.</li>
    </ul>
  </div>
  <figure style="position: relative; flex: 0 0 200px; width: 200px; margin: 0 auto;">
    <img src="../Images/Pexels_2881229_fiber_switch_cables.jpg" alt="Bundles of teal fiber optic cables plugged into the ports of a network switch" width="200" style="display: block;">
    <figcaption style="position: absolute; top: 100%; left: 0; right: 0; text-align: center; font-size: small;">Photo: Brett Sayles, <a href="https://www.pexels.com/photo/2881229/">Pexels</a>, <a href="https://www.pexels.com/license/">Pexels License</a></figcaption>
  </figure>
</div>

This week's work supports these [course learning outcomes](../CS213_Syllabus.md#learning-outcomes):

- **Outcome 1:** Understand recent developments in the field of AI.
- **Outcome 5:** Run small LLMs "locally" on a consumer grade computer and write software to use a local LLM.
- **Outcome 6:** Write software that uses AI agents.

## Announcements

- **Term project proposal: due Thursday, Feb. 11**
   See Canvas for the requirements.
- **No class Monday, Feb. 15**
   The college is closed next Monday for Presidents Day. Our Tuesday class meets as usual.

## Discussion

Do you have any questions or comments about:

- The midterm quiz?
- Your term project proposal?
- The reading on model routers?
- Anything else?

## Things to Do This Week

- Tuesday 2/9
  - Class: Model routers.
- Thursday 2/11
  - Term project proposal.
  - Class: Building a router.
- Saturday 2/13
  - Lab 5 beta version&mdash;when it's complete (bugs are OK), share a link to its GitHub repository with your lab partner on Discord.
- Sunday 2/14
  - Quiz 5 over this week's reading.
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
