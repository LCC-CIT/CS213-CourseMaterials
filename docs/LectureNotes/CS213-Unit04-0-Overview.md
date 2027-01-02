---
title: Week 4 Overview
description: What's happening in CS 213 during week 4
keywords: Announcements, Due Dates, Help
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Week 4 Overview for Winter 2027</h1>

<h2>Jan. 25 through Jan. 31</h2>



| Topics | |
| --- | --- |
| 1. Running local models | 6. Using a model router |
| 2. AI assisted and agentic coding | 7. Implementing RAG |
| 3. Local inference in an app | 8. Fine-tuning a model |
| <mark>4. Tool use: function calling, MCP</mark> | 9. Quantizing a model |
| 5. Preview of topics 6&ndash;9, midterm | 10. Current topics, term project |
|  | 11. Presentations, final |



<h2>Contents</h2>

[TOC]

## This Week's Learning Objectives

In CS 212 you built an MCP weather server and client from a tutorial, and the host ran the tool calls for you. This week you'll write the tool-calling loop yourself, build an MCP server with more than tools, run it over the network, and measure how well local models use tools.

<div style="display: flex; flex-wrap: wrap; align-items: center; gap: 1em 1.5em; margin-bottom: 4.5em;">
  <div style="flex: 1 1 300px;">
    <p style="margin-top: 0;">By the end of this week you will:</p>
    <ul style="margin-bottom: 0;">
      <li>Write your own multi-step tool-calling loop, the core of every agent harness.</li>
      <li>Build an MCP server with tools, resources, and prompts, and run it over Streamable HTTP.</li>
      <li>Write an MCP client that uses more than one server.</li>
      <li>Measure how well local and cloud models use tools in <a href="../Labs/Lab04-ToolUse/CS213-Lab04-ToolUse.html">Lab 4</a>.</li>
    </ul>
  </div>
  <figure style="position: relative; flex: 0 0 200px; width: 200px; margin: 0 auto;">
    <img src="../Images/Model_Context_Protocol_Component_diagram.svg" alt="Diagram of a host containing two MCP clients, each connected through a transport layer to an MCP server in its own process" width="200" style="display: block;">
    <figcaption style="position: absolute; top: 100%; left: 0; right: 0; text-align: center; font-size: small;">Diagram: modelcontextprotocol developers, <a href="https://commons.wikimedia.org/wiki/File:Model_Context_Protocol_Component_diagram.svg">Wikimedia Commons</a>, <a href="https://opensource.org/license/mit">MIT</a></figcaption>
  </figure>
</div>

This week's work supports these [course learning outcomes](../CS213_Syllabus.md#learning-outcomes):

- **Outcome 3:** Write software that uses or can be used by AI through the Model Context Protocol MCP.
- **Outcome 5:** Run small LLMs "locally" on a consumer grade computer and write software to use a local LLM.
- **Outcome 6:** Write software that uses AI agents.

## Announcements

- **Midterm quiz next week**
   The midterm quiz is Thursday, Feb. 4, for the hybrid section. Online students, see Canvas for dates and locations.
- **Term project proposal coming up**
   The proposal is due Thursday, Feb. 11. Start thinking about your project idea.

## Discussion

Do you have any questions or comments about:

- Lab 3&mdash;local inference in an app?
- The reading on function calling and MCP?
- Anything else?

## Things to Do This Week

- Tuesday 1/26
  - Lab 3 code review for your lab partner.
  - Class: Function calling.
- Thursday 1/28
  - Lab 3 production version.
  - Class: MCP and local models.
- Saturday 1/30
  - Lab 4 beta version&mdash;when it's complete (bugs are OK), share a link to its GitHub repository with your lab partner on Discord.
- Sunday 1/31
  - Quiz 4 over this week's reading.
  - Start reviewing for the midterm.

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
