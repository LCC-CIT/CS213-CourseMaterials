---
title: Week 10 Overview
description: What's happening in CS 213 during week 10
keywords: Announcements, Due Dates, Help
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Week 10 Overview for Winter 2027</h1>

<h2>Mar. 8 through Mar. 14</h2>



| Topics | |
| --- | --- |
| 1. Running local models | 6. Using a model router |
| 2. AI assisted and agentic coding | 7. Implementing RAG |
| 3. Local inference in an app | 8. Fine-tuning a model |
| 4. Tool use: function calling, MCP | 9. Quantizing a model |
| 5. Preview of topics 6&ndash;9, midterm | <mark>10. Current topics, term project</mark> |
|  | 11. Presentations, final |



<h2>Contents</h2>

[TOC]

## This Week's Learning Objectives

This week we'll look at current topics in AI programming. *Decision models*, such as Jev, make fast structured decisions instead of writing text, and *agent harnesses* are the programs that run AI agents. You'll also finish your term project.

<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 1em 1.5em; margin-bottom: 4.5em;">
  <div style="flex: 1 1 300px;">
    <p style="margin-top: 0;">By the end of this week you will:</p>
    <ul style="margin-bottom: 0;">
      <li>Know about some recent developments in AI programming.</li>
      <li>Understand what a decision model like Jev does, and when to use one instead of an LLM.</li>
      <li>Understand what an agent harness does, and how it relates to the tools you used this term.</li>
      <li>Finish your term project and prepare your presentation.</li>
      <li>Optional: distill a large model into a small one, in the <a href="CS213-Unit10-3-Distillation.html">Model Distillation</a> notes and <a href="../Labs/Lab09-Distillation/CS213-Lab09-Distillation.html">Lab 9</a>.</li>
    </ul>
  </div>
  <figure style="position: relative; flex: 0 0 200px; width: 200px; margin: 0 auto;">
    <img src="../Images/Pexels_4974915_solo_dev_desk.jpg" alt="A person at a desk, chin in hand, reading documentation on a large monitor with a laptop showing code beside it" width="200" style="display: block;">
    <figcaption style="position: absolute; top: 100%; left: 0; right: 0; text-align: center; font-size: small;">Photo: Olia Danilevich, <a href="https://www.pexels.com/photo/4974915/">Pexels</a>, <a href="https://www.pexels.com/license/">Pexels License</a></figcaption>
  </figure>
</div>

This week's work supports these [course learning outcomes](../CS213_Syllabus.md#learning-outcomes):

- **Outcome 1:** Understand recent developments in the field of AI.
- **Outcome 6:** Write software that uses AI agents.
- **Outcome 7:** Apply critical thinking and actions in response to social and ethics issues presented by AI.

## Announcements

- **Final quiz and term project presentations: Tuesday, Mar. 16** (hybrid section)
   Online students, see Canvas for dates and locations.
- **Late work**
   No late assignments will be accepted after Tuesday of week 11, Mar. 16.
- **Optional distillation lab**
   Lab 9 is optional. It's due Tuesday, Mar. 16.

## Discussion

Do you have any questions or comments about:

- Lab 8&mdash;quantization?
- Your term project?
- Anything else?

## Things to Do This Week

- Tuesday 3/9
  - Lab 8 code review for your lab partner.
  - Term project code review for your lab partner.
  - Class: Current topics.
- Thursday 3/11
  - Lab 8 production version.
  - Term project production version.
  - Class: Term project workshop.
- Sunday 3/14
  - Prepare your term project presentation.
  - Review for the final quiz.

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
