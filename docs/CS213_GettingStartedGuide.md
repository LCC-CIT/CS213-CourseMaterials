---
title: CS 213 Getting Started Guide
---

<h1>CS 213: Artificial Intelligence Programming 2</h1>

<h2>Getting Started Guide</h2>

<h3>Contents</h3>

[TOC]

## Introduction

Welcome to CS 213!

This course picks up where CS 212 left off. In CS 212 you learned how AI models work, wrote code with the help of AI, called an LLM from your own programs, and were introduced to the Model Context Protocol (MCP). In CS 213 you will go further with LLMs. You will:

- Run small LLMs on your own computer and write programs that use them.
- Use AI coding agents to write and test software.
- Give models tools to use, through function calling and MCP.
- Use a model router, and add *retrieval-augmented generation* (RAG) to an app.
- Fine-tune and quantize open models.

### Time commitment

You should set aside at least <u>12 hours a week</u> for learning activities. This includes 4 hours in class (or for online students: participating live on Zoom or watching recordings of the lectures) plus at least 8 hours studying and doing lab assignments outside of class.

### First Steps

Here are the things you should do to get ready for this course:

1. Finish reading this guide.

2. Read the [Syllabus](CS213_Syllabus.md).

3. Check the software you already have from CS 212, and install what is new. See [Software You Will Need](#software-you-will-need) below.

4. If it has been a while since you took CS 212, look over the [skills you will need](#skills-you-will-need) and review any that are rusty.

5. Look at the **Week 1** module on Canvas (accessible from the course **Home** page):

   - Read the **objectives**.
   - Under the **reading** heading, take note of the assigned reading and <u>schedule time</u> to do the reading and exercises this week.
   - Under **Activities**:
     - Introduce yourself on the class Discord server.
     - Take note of the due dates for the rest of the activities and <u>schedule time</u> to complete them.

### Class Meetings and Office Hours

Come to class in person or via Zoom or watch the class Zoom recordings.

- There are Zoom links in the syllabus.
- All Zoom links for live class sessions, lecture recordings, and Zoom office hours can be found in the **Zoom Pro** app in our Canvas course: click **Zoom Pro** in the course navigation menu on the left side of the course.

Come see me during office hours&mdash;drop in! No appointment needed. Come get help with assignments, discuss programming and AI, or just to say "hi". If you would like to meet at another time you can message me to make an appointment.

## Basic Technology and Computer Skills

### Software You Will Need

All of the software required for this class is free. You can use Windows, macOS, or Linux.

#### Software You Already Have from CS 212

If you are using the same computer you used for CS 212, you should only need to check that everything still works:

- <a href="https://code.visualstudio.com" target="_blank">Visual Studio Code</a>, for writing Python code. To get the latest version, choose **Check for Updates** from the *Help* menu (Windows) or the *Code* menu (macOS).
- <a href="https://docs.astral.sh/uv/getting-started/installation/" target="_blank">uv</a>, for managing Python projects, their packages, and Python itself.
- A <a href="https://github.com/" target="_blank">GitHub</a> account. If you haven't done it yet, sign up for the free student benefits at <a href="https://github.com/education" target="_blank">GitHub Education</a>.
- <a href="https://discord.com/" target="_blank">Discord</a>, for class communication and collaboration with your team. CS 213 has its own invitation link: TBD
- <a href="https://zoom.us/" target="_blank">Zoom</a>, for participating in class or office hours remotely.
- A web browser, a PDF reader, a media player, and office software such as Microsoft Office 365, Google Docs, or LibreOffice.

To check `uv` and Python, open a terminal and run these commands. Each one should print a version number. You need Python 3.10 or newer.

```
uv --version
uv run python --version
```

If you called an LLM through an API service such as <a href="https://openrouter.ai/" target="_blank">OpenRouter</a> in CS 212, sign in and make sure that your account and API key still work.

#### If You Are Starting with a New Computer

Set up your computer in this order:

1. Install the general software in the <a href="https://lcc-cit.github.io/CS212-CourseMaterials/CS212_GettingStartedGuide.html#software-you-will-need" target="_blank">CS 212 Getting Started Guide</a>, including Visual Studio Code.
2. <a href="https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/CS212-Unit02-5-PythonProjects.html#install-uv" target="_blank">Install uv</a>.
3. Run the two commands above to check your work. If you don't have Python, `uv` will download it for you.

#### New Software for CS 213

- [Jan](https://www.jan.ai/), a free program that downloads and runs LLMs on your own computer. It includes [llama.cpp](https://github.com/ggml-org/llama.cpp), the software that runs the models. You will use Jan in the first week, for Lab 1.

You can wait and install Jan as part of the lab, but <u>check your computer now</u> so there are no surprises. You need:

- One of these computers:
  - Windows 10 or newer, or Linux, with an x64 processor that supports AVX2. Most Intel processors made since 2013 and AMD processors made since 2015 do. Windows computers with an ARM64 processor will also work.
  - A Mac with Apple Silicon (M1 or newer) and macOS 14 or newer. Jan can't run local models on Intel Macs.
- At least 8 GB of memory (RAM). 16 GB is better.
- About 15 GB of free disk space.

You do **not** need a powerful computer or a GPU. A small model runs on an ordinary laptop, just more slowly. Jan's website lists a minimum amount of GPU memory, but that only matters if you want to run models on a GPU. The lab instructions explain how to [install Jan and choose a model](Labs/Lab01-LocalLLM/CS213_LocalLLM_Instructions.md#part-1-install-jan-llamacpp-and-a-model) that fits your computer's memory.

Jan and a model together are a large download. If your internet connection is slow, plan to do the download on campus.

**If your computer can't run Jan**, contact your instructor early in the first week to arrange another computer.

Other software may be needed for topics later in the term. The lab instructions will tell you what to install.

### Skills You Will Need

This course builds on what you learned in CS 212. You should be able to do the things in this table. If you are out of practice, use the links to review.

| **Skill** | **Review** |
| --- | --- |
| Write Python programs that use functions, lists, dictionaries, and files | <a href="https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/PythonCrashCourse.html" target="_blank">Python Crash Course</a> |
| Make a Python project and add packages to it with `uv` | <a href="https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/CS212-Unit02-5-PythonProjects.html" target="_blank">Python Projects</a> |
| Use an AI assistant to help you write code, and check its work | <a href="https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/CS212-Unit07-2-AI-AssistedCoding.html" target="_blank">AI-Assisted Coding</a> |
| Call an LLM from a Python program, and keep your API key out of your code | <a href="https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/CS212-Unit08-1-ChatCompletionAPI.html" target="_blank">Chat Completion API</a> |
| Explain what an MCP server and an MCP client do | <a href="https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/CS212-Unit09-1-MCP.html" target="_blank">Model Context Protocol</a> |

You will use `uv` and run a Python program that calls an LLM in Lab 1, so review those two skills first.

## Course Structure

If you took CS 212, the structure of this course will be familiar. It is broken into topical weekly modules. The weeks start on Monday and end on Sunday. Weeks 1–4 and 6–9 are each broken into four sections: Objectives, Reading, Lecture Notes and Activities.

### Objectives

Each week includes a set of objectives that are helpful to read before starting your work for the week.

### Reading

There is no textbook. Links to the online reading required for the week will be listed here.

### Activities

Activities include lab assignments, code reviews, reading quizzes, and a term project, all of which have due dates. The midterm and final quizzes are closed-book exams taken during weeks 5 and 11. You may bring one sheet of notes. See the [Syllabus](CS213_Syllabus.md#midterm-and-final-quizzes) for details.

#### Lab assignments

In weeks 1–4 and 6–9 you will have a lab assignment. This is a hands-on programming assignment. The instructions for each lab will tell you how you may use AI in that lab.

#### Lab Partners

Each of you will be assigned to a team with one or two lab partners on Canvas. When a lab has different versions (A, B, and C), each lab partner will do a different version. This allows each student to look at the other’s work and give them help and feedback without seeing a solution to their own assignment.

#### Getting and Giving a Code Review

Code reviews work the same way they did in CS 212. For each lab that has a code review:

| **When** | **What to do** |
| --- | --- |
| By Saturday | Share the beta (draft) version of your lab work in your team's Discord channel. |
| By Tuesday | Check your lab partner's work and complete the "Beta" column of the code review form. Share the review in your team's Discord channel and submit it on Canvas. |
| By Thursday | Revise your own work, and fill out the "Production" column of the review you received. Submit the production version of your lab work and the completed form on Canvas. |

#### What to Do If Something Goes Wrong

- Q: What if my lab partner didn’t post a beta version for me to review?

  A: Communicate with them and find out when they will have a beta version ready. Remind them that a beta version doesn’t need to be fully complete. Review their code for them when they send it. As long as you review your partner’s code before the due date for the final version, your review won’t be counted late.

- Q: What if I have already communicated with my lab partner and they haven’t responded or they have said they won’t be posting a beta version anytime soon?

  A: You can do a code review for someone else. Or, you can post an offer in the Discord discussion channel to see if anyone wants an additional review of their most recent lab.

- Q: What if my lab partner didn’t send me a code review by the deadline?

  A: You can ask someone else to give you a review, or as long as you have already posted your beta version, you can review your own code and put a note in the comments section saying your partner didn't give you a review by the deadline.

#### Additional Questions

- Q: Can I do a code review for someone else in addition to my lab partner?

  A: Sure, it is good experience for you and helpful for the other person. If the lab has different versions, they need to have done a different version than the one you did.

- Q: Can I get more than one code review for a particular lab?

  A: Sure, it’s fine for someone else, in addition to your lab partner, to review your code. If the lab has different versions, they need to have done a different version than the one you did.

## Online Course Communication

All course communication (via e-mail, Discord, Canvas Inbox, discussion forums, video chat, etc.) should be clear, concise, and respectful. Do your best to use complete sentences with standard spelling, grammar and punctuation.

<a href="https://coursedesign.colostate.edu/obj/corerulesnet.html" target="_blank">The Core Rules of Netiquette</a>, adapted by Colorado State University from Virginia Shea's book *Netiquette*, is a guide to respectful and constructive communication online.

We will be using Discord for communication and collaboration in this class. See the *Discord* page in the *Start Here* module on Canvas for an invitation link to the class Discord server. Questions about the course should be posted on Discord in the *Discussion* channel. Questions that relate specifically to you, such as grades or extensions, should be sent to your instructor via e-mail or Canvas Inbox. E-mails to your instructor or e-mails to another department regarding support issues should include your course number and section (online vs. hybrid/in person).

Course announcements will be posted by the instructor on Canvas Announcements and on the Discord *Announcements* channel. Students are expected to check for announcements regularly (at least every class day). Any questions about announcements can be posted on the Discord *Discussion* channel.

## Canvas Support

Our course is on LCC's Canvas site, <a href="https://canvas.lanecc.edu" target="_blank">canvas.lanecc.edu</a>. Help links can be found by clicking on the **Help** icon in the global navigation menu on the left side of Canvas. Canvas support is available 24/7 via live chat or phone, along with self-help Canvas Guides.

Support information and technical assistance from LCC's Student Help Desk (SHeD) is also available at <a href="https://support.lanecc.edu" target="_blank">support.lanecc.edu</a> or <a href="https://library.lanecc.edu/shed" target="_blank">library.lanecc.edu/shed</a>.
