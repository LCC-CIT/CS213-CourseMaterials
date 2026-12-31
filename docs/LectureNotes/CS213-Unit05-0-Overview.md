---
title: Week 5 Overview
description: What's happening in CS 213 during week 5
keywords: Announcements, Due Dates, Help
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Week 5 Overview for Winter 2027</h1>

<h2>Feb. 1 through Feb. 7</h2>



| Topics | |
| --- | --- |
| 1. Running local models | 6. Using a model router |
| 2. AI assisted and agentic coding | 7. Implementing RAG |
| 3. Local inference in an app | 8. Fine-tuning a model |
| 4. Tool use: function calling, MCP | 9. Quantizing a model |
| <mark>5. Preview of topics 6&ndash;9, midterm</mark> | 10. Current topics, term project |
|  | 11. Presentations, final |



<h2>Contents</h2>

[TOC]

## This Week's Learning Objectives

This is midterm week. On Tuesday we'll review weeks 1&ndash;4 and preview the second half of the term: model routers, RAG, fine-tuning, and quantization. Start thinking about which of these you'd like to use in your term project.

<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 1em 1.5em; margin-bottom: 4.5em;">
  <div style="flex: 1 1 300px;">
    <p style="margin-top: 0;">By the end of this week you will:</p>
    <ul style="margin-bottom: 0;">
      <li>Review the main ideas from weeks 1&ndash;4.</li>
      <li>Know what's coming in weeks 6&ndash;9, and how each topic could fit into your term project.</li>
      <li>Take the midterm quiz.</li>
      <li>Choose an idea for your term project proposal, due next week.</li>
      <li>Optional: learn to use AI as a first-pass code reviewer, in the <a href="CS213-Unit05-3-AiCodeReview.html">AI Code Review</a> notes and the <a href="../Labs/LabOptional-AiCodeReview/CS213-OptionalLab-AiCodeReview.html">optional AI code review lab</a>.</li>
    </ul>
  </div>
  <figure style="position: relative; flex: 0 0 200px; width: 200px; margin: 0 auto;">
    <img src="../Images/Students_taking_computerized_exam.jpg" alt="Students seated at rows of computers in a classroom, taking an exam on screen" width="200" style="display: block;">
    <figcaption style="position: absolute; top: 100%; left: 0; right: 0; text-align: center; font-size: small;">Photo: Michael Surran, <a href="https://commons.wikimedia.org/wiki/File:Students_taking_computerized_exam.jpg">Wikimedia Commons</a>, <a href="https://creativecommons.org/licenses/by-sa/2.0/">CC BY-SA 2.0</a></figcaption>
  </figure>
</div>

This week's work supports these [course learning outcomes](../CS213_Syllabus.md#learning-outcomes):

- **Outcome 1:** Understand recent developments in the field of AI.
- **Outcome 2:** Effectively use AI to write and test computer software.
- **Outcome 3:** Write software that uses or can be used by AI through the Model Context Protocol MCP.
- **Outcome 5:** Run small LLMs "locally" on a consumer grade computer and write software to use a local LLM.

## Announcements

- **Midterm quiz: Thursday, Feb. 4** (hybrid section)
   The quiz is closed book, but you may bring one 8&frac12; &times; 11 sheet of notes. Online students, see Canvas for dates and locations.
- **Term project proposal: due next week, Thursday, Feb. 11**
   See the preview of topics 6&ndash;9 for ideas, and Canvas for the requirements.
- **No reading quiz this week.**
- **Optional lab: AI code review**
   If you'd like to try it, the optional lab is due Sunday, Feb. 7. It pairs well with the Lab 4 code review you're doing this week.

## Discussion

Do you have any questions or comments about:

- Lab 4&mdash;tool use?
- Anything you'd like reviewed before the midterm?
- Anything else?

## Things to Do This Week

- Tuesday 2/2
  - Lab 4 code review for your lab partner.
  - Class: Review and preview of topics 6&ndash;9.
- Thursday 2/4
  - Lab 4 production version.
  - Midterm quiz (hybrid section).
- Sunday 2/7
  - Start your term project proposal, due Thursday 2/11.
  - Start next week's reading.
  - Optional AI code review lab.

## Reminders

### Getting Help

#### Office Hours

- I have drop-in office hours in person and on <a href="https://lanecc.zoom.us/j/8982554800" target="_blank">Zoom</a>:

  - M, W 4:00&ndash;4:50 in building 19, room 152 (my office) and on <a href="https://lanecc.zoom.us/j/8982554800" target="_blank">Zoom</a>.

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
