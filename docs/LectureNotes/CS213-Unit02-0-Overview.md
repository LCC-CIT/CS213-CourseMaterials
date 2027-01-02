---
title: Week 2 Overview
description: What's happening in CS 213 during week 2
keywords: Announcements, Due Dates, Help
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Week 2 Overview for Winter 2027</h1>

<h2>Jan. 11 through Jan. 17</h2>



| Topics | |
| --- | --- |
| 1. Running local models | 6. Using a model router |
| <mark>2. AI assisted and agentic coding</mark> | 7. Implementing RAG |
| 3. Local inference in an app | 8. Fine-tuning a model |
| 4. Tool use: function calling, MCP | 9. Quantizing a model |
| 5. Preview of topics 6&ndash;9, midterm | 10. Current topics, term project |
|  | 11. Presentations, final |



<h2>Contents</h2>

[TOC]

## This Week's Learning Objectives

In CS 212 you used an AI coding assistant to build a new app, as its architect and inspector. This week you'll look inside coding agents, configure and extend them, and use them the way teams do: on existing code, with issues, pull requests, continuous integration, and agent reviews.

<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 1em 1.5em; margin-bottom: 4.5em;">
  <div style="flex: 1 1 300px;">
    <p style="margin-top: 0;">By the end of this week you will:</p>
    <ul style="margin-bottom: 0;">
      <li>Review the AI-assisted coding practices from CS 212.</li>
      <li>Understand how a coding agent works inside: the agent loop, context, permissions, and extensions such as hooks and subagents.</li>
      <li>Use a coding agent on code you didn't write, with pull requests and continuous integration.</li>
      <li>Fix an issue in an existing codebase with an agent, and have another agent review it, in <a href="../Labs/Lab02-AgenticCoding/CS213-Lab02-AgenticCoding.html">Lab 2</a>.</li>
    </ul>
  </div>
  <figure style="position: relative; flex: 0 0 200px; width: 200px; margin: 0 auto;">
    <img src="../Images/Coding_agent_permission_prompt.jpg" alt="A coding agent in a terminal shows test code it wrote and asks permission to create the file, with the choices yes, yes to all edits, and no" width="200" style="display: block;">
    <figcaption style="position: absolute; top: 100%; left: 0; right: 0; text-align: center; font-size: small;">Photo: Bernd Dittrich (cropped), <a href="https://unsplash.com/photos/coding-on-a-dark-theme-computer-screen-9-U8xW54Le0">Unsplash</a>, <a href="https://unsplash.com/license">Unsplash License</a></figcaption>
  </figure>
</div>

This week's work supports these [course learning outcomes](../CS213_Syllabus.md#learning-outcomes):

- **Outcome 2:** Effectively use AI to write and test computer software.
- **Outcome 6:** Write software that uses AI agents.
- **Outcome 7:** Apply critical thinking and actions in response to social and ethics issues presented by AI.

## Announcements

- **Last day for a refund**
   Monday, Jan. 11, is the last day to get a refund if you drop a class.
- **No class Monday, Jan. 18**
   The college is closed next Monday for the Martin Luther King Jr. holiday. Our Tuesday and Thursday classes aren't affected.

## Discussion

Do you have any questions or comments about:

- Lab 1&mdash;running a local model?
- The reading on agentic coding?
- Anything else?

## Things to Do This Week

- Tuesday 1/12
  - Class: AI assisted and agentic coding.
  - Lab 1 peer review is due.
- Thursday 1/14
  - Class: Managing a coding agent.
  - The production version of Lab 1 is due.
- Saturday 1/16
  - Lab 2 beta version&mdash;when it's complete (bugs are OK), share a link to its GitHub repository with your lab partner on Discord.
- Sunday 1/17
  - Quiz 2 over this week's reading.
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
