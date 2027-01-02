---
title: Week 1 Overview
description: What's happening in CS 213 during week 1
keywords: Announcements, Due Dates, Help
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Week 1 Overview for Winter 2027</h1>

<h2>Jan. 4 through Jan. 10</h2>



| Topics | |
| --- | --- |
| <mark>1. Running local models</mark> | 6. Using a model router |
| 2. AI assisted and agentic coding | 7. Implementing RAG |
| 3. Local inference in an app | 8. Fine-tuning a model |
| 4. Tool use: function calling, MCP | 9. Quantizing a model |
| 5. Preview of topics 6&ndash;9, midterm | 10. Current topics, term project |
|  | 11. Presentations, final |



<h2>Contents</h2>

[TOC]

## This Week's Learning Objectives

Welcome to CS 213! In CS 212 your programs called *cloud models* over the internet. This week you'll run Large Language Models (LLMs) on your own computer, learn about the different types of models, and call a *local model* from a Python program.

<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 1em 1.5em; margin-bottom: 4.5em;">
  <div style="flex: 1 1 300px;">
    <p style="margin-top: 0;">By the end of this week you will:</p>
    <ul style="margin-bottom: 0;">
      <li>Explain when a local model is a good choice and when a cloud model is better.</li>
      <li>Understand the different types of models, and how size and quantization affect memory, speed, and quality.</li>
      <li>Choose a model that fits your computer's memory.</li>
      <li>Run a model with LM Studio and call it from a Python program, in <a href="../Labs/Lab01-LocalLLM/CS213-Lab01-LocalModels.html">Lab 1</a>.</li>
    </ul>
  </div>
  <figure style="position: relative; flex: 0 0 200px; width: 200px; margin: 0 auto;">
    <img src="../Images/Pexels_4974912_solo_coding_two_laptops.jpg" alt="Hands typing on a laptop with several terminal windows open, next to a second laptop on a wooden table" width="200" style="display: block;">
    <figcaption style="position: absolute; top: 100%; left: 0; right: 0; text-align: center; font-size: small;">Photo: Olia Danilevich, <a href="https://www.pexels.com/photo/4974912/">Pexels</a>, <a href="https://www.pexels.com/license/">Pexels License</a></figcaption>
  </figure>
</div>

This week's work supports these [course learning outcomes](../CS213_Syllabus.md#learning-outcomes):

- **Outcome 1:** Understand recent developments in the field of AI.
- **Outcome 5:** Run small LLMs "locally" on a consumer grade computer and write software to use a local LLM.

## Announcements

- **No-show/drop**
   Be aware of LCC's <u>no-show/drop</u> policy. You must complete at least one activity, such as Quiz 1, during the first week or you will be dropped from the class!
- **Last day for a refund**
   Next Monday, Jan. 11, is the last day to get a refund if you drop a class.
- **Lab partner teams are set**
   Your team is listed on the *People* page in Canvas, under *Teams*. Most teams are carried over from CS 212. Say hello to your lab partners in your team's Discord channel.
- **Start the Lab 1 downloads early**
   You'll download 6 to 8 GB of models for Lab 1, and you need about 15 GB of free disk space. The downloads can take an hour or more on a slow connection, so you may want to do them on campus.

## Discussion

Do you have any questions or comments about:

- The syllabus or the Getting Started Guide?
- Setting up your computer for this class?
- Anything else?

## Things to Do This Week

- Before Tuesday's class, or as soon as you can
  - Read the [Getting Started Guide](../CS213_GettingStartedGuide.md) and the [Syllabus](../CS213_Syllabus.md).
  - Join the class Discord server and introduce yourself. The invitation link is on the *Discord* page in Canvas.
- Tuesday 1/5
  - Class: Introduction to the course and running local models.
  - Read the lecture notes, [Intro to Using Local Models](CS213-Unit01-1-LocalModels.md).
  - Start [Lab 1](../Labs/Lab01-LocalLLM/CS213-Lab01-LocalModels.md). This lab has a peer review instead of a code review. The production version is due next Thursday, 1/14.
- Thursday 1/7
  - Class: Types of models and choosing a model.
  - Meet with your lab partner team.
- Saturday 1/9
  - Lab 1 beta version&mdash;when it's complete (bugs are OK), share it with your lab partner on Discord.
- Sunday 1/10
  - Quiz 1 over this week's reading.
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

---

