---
title: Week 9 Overview
description: What's happening in CS 213 during week 9
keywords: Announcements, Due Dates, Help
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Week 9 Overview for Winter 2027</h1>

<h2>Mar. 1 through Mar. 7</h2>



| Topics | |
| --- | --- |
| 1. Running local models | 6. Using a model router |
| 2. AI assisted and agentic coding | 7. Implementing RAG |
| 3. Local inference in an app | 8. Fine-tuning a model |
| 4. Tool use: function calling, MCP | <mark>9. Quantizing a model</mark> |
| 5. Preview of topics 6&ndash;9, midterm | 10. Current topics, term project |
|  | 11. Presentations, final |



<h2>Contents</h2>

[TOC]

## This Week's Learning Objectives

In week 1 you chose a quantized model to fit your computer's memory. This week you'll quantize a model yourself. You'll learn how quantization formats work, convert a model to GGUF with llama.cpp, and measure what you gain in size and speed and what you lose in quality.

<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 1em 1.5em; margin-bottom: 4.5em;">
  <div style="flex: 1 1 300px;">
    <p style="margin-top: 0;">By the end of this week you will:</p>
    <ul style="margin-bottom: 0;">
      <li>Explain how quantization reduces a model's size, and what it costs in quality.</li>
      <li>Compare common formats: GGUF, GPTQ, AWQ, and MLX.</li>
      <li>Convert a model to GGUF and quantize it with llama.cpp.</li>
      <li>Measure size, speed, and quality before and after quantizing, in <a href="../Labs/Lab08-Quantization/CS213-Lab08-Quantization.html">Lab 8</a>.</li>
    </ul>
  </div>
  <figure style="position: relative; flex: 0 0 200px; width: 200px; margin: 0 auto;">
    <img src="../Images/IEEE_754r_Half_Floating_Point_Format.svg" alt="Diagram of the 16 bits in a half-precision floating point number: 1 sign bit, 5 exponent bits, and 10 fraction bits" width="200" style="display: block;">
    <figcaption style="position: absolute; top: 100%; left: 0; right: 0; text-align: center; font-size: small;">Diagram: Habbit, <a href="https://commons.wikimedia.org/wiki/File:IEEE_754r_Half_Floating_Point_Format.svg">Wikimedia Commons</a>, <a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA 3.0</a></figcaption>
  </figure>
</div>

This week's work supports these [course learning outcomes](../CS213_Syllabus.md#learning-outcomes):

- **Outcome 4:** Fine-tune open LLMs for use in custom software applications.
- **Outcome 5:** Run small LLMs "locally" on a consumer grade computer and write software to use a local LLM.

## Announcements

- **Term project**
   The term project code review and production version are due next week. Make sure your project is on track.

## Discussion

Do you have any questions or comments about:

- Lab 7&mdash;fine-tuning?
- The reading on quantization?
- Your term project?
- Anything else?

## Things to Do This Week

- Tuesday 3/2
  - Lab 7 code review for your lab partner.
  - Class: How quantization works.
- Thursday 3/4
  - Lab 7 production version.
  - Class: Quantizing a model with llama.cpp.
- Saturday 3/6
  - Lab 8 beta version&mdash;when it's complete (bugs are OK), share a link to its GitHub repository with your lab partner on Discord.
  - Term project beta version&mdash;share it with your lab partner.
- Sunday 3/7
  - Quiz 8 over this week's reading.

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
