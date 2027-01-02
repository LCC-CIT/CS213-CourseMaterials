---
title: Week 8 Overview
description: What's happening in CS 213 during week 8
keywords: Announcements, Due Dates, Help
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Week 8 Overview for Winter 2027</h1>

<h2>Feb. 22 through Feb. 28</h2>



| Topics | |
| --- | --- |
| 1. Running local models | 6. Using a model router |
| 2. AI assisted and agentic coding | 7. Implementing RAG |
| 3. Local inference in an app | <mark>8. Fine-tuning a model</mark> |
| 4. Tool use: function calling, MCP | 9. Quantizing a model |
| 5. Preview of topics 6&ndash;9, midterm | 10. Current topics, term project |
|  | 11. Presentations, final |



<h2>Contents</h2>

[TOC]

## This Week's Learning Objectives

*Fine-tuning* trains an existing model further on your own examples, so that it learns a style, a format, or a task. This week you'll learn when fine-tuning is worth it compared with prompting or RAG, how LoRA makes it possible on modest hardware, and how to fine-tune a small open model.

<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 1em 1.5em; margin-bottom: 4.5em;">
  <div style="flex: 1 1 300px;">
    <p style="margin-top: 0;">By the end of this week you will:</p>
    <ul style="margin-bottom: 0;">
      <li>Decide when to use prompting, RAG, or fine-tuning.</li>
      <li>Understand full fine-tuning, LoRA, and QLoRA.</li>
      <li>Prepare a training dataset.</li>
      <li>Fine-tune a small open model and compare it with the original, in <a href="../Labs/Lab07-FineTuning/CS213-Lab07-FineTuning.html">Lab 7</a>.</li>
    </ul>
  </div>
  <figure style="position: relative; flex: 0 0 200px; width: 200px; margin: 0 auto;">
    <img src="../Images/Hand_on_mixing_board.jpg" alt="A hand adjusting one of many sliders on an audio mixing board" width="200" style="display: block;">
    <figcaption style="position: absolute; top: 100%; left: 0; right: 0; text-align: center; font-size: small;">Photo: hanmaili, <a href="https://commons.wikimedia.org/wiki/File:Fader_tweaked_on_Mackie_D8B_Digital_Mixer_%282011-07-04_by_hanmaili%29_pixabay_-_225498.jpg">Wikimedia Commons</a>, <a href="https://creativecommons.org/publicdomain/zero/1.0/">CC0</a></figcaption>
  </figure>
</div>

This week's work supports these [course learning outcomes](../CS213_Syllabus.md#learning-outcomes):

- **Outcome 4:** Fine-tune open LLMs for use in custom software applications.
- **Outcome 7:** Apply critical thinking and actions in response to social and ethics issues presented by AI.

## Announcements

- **Last day for schedule changes**
   Friday, Feb. 26, is the last day to change your schedule.
- **GPU time**
   Lab 7 needs a GPU. You'll use the class's NVIDIA DGX Spark workstations. Training jobs wait in a queue, so start early. <!-- TODO: how students get access -->

## Discussion

Do you have any questions or comments about:

- Lab 6&mdash;RAG?
- The reading on fine-tuning?
- Anything else?

## Things to Do This Week

- Tuesday 2/23
  - Lab 6 code review for your lab partner.
  - Class: Introduction to fine-tuning.
- Thursday 2/25
  - Lab 6 production version.
  - Class: The fine-tuning workflow.
- Saturday 2/27
  - Lab 7 beta version&mdash;when it's complete (bugs are OK), share a link to its GitHub repository with your lab partner on Discord.
- Sunday 2/28
  - Quiz 7 over this week's reading.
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
