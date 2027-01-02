---
title: CS 213 Getting Started Guide
---

<h1>CS 213: Artificial Intelligence Programming 2</h1>

<h2>Getting Started Guide</h2>

<h3>Contents</h3>

[TOC]

## Introduction

Welcome to CS 213, AI Programming 2 !

This course is a continuation of CS 212. In CS 212 you learned how to train ML models, how LLMs work, how to use AI for coding and how to integrate AI into apps you created. In CS 213 you will go further with LLMs. This guide will help you get ready. The [Syllabus](CS213_Syllabus.md) has the learning outcomes, grading policies,  schedule and other details about the class.

### Time commitment

You should set aside at least <u>12 hours a week</u> for learning activities. This includes 4 hours in class (or for online students: participating live on Zoom or watching recordings of the lectures) plus at least 8 hours studying and doing lab assignments outside of class.

### First Steps

Here are the things you should do to get ready for this course:

1. Finish reading this guide.

2. Read the [Syllabus](CS213_Syllabus.md).

3. Install or update the software for this course, and check that it works. See [Software You Will Need](#software-you-will-need) below.

4. If it has been a while since you took CS 212, look over the [skills you will need](#skills-you-will-need) and review any that are rusty.

5. Look at the Week 1 module on Canvas (accessible from the course *Home* page):

   - Read the objectives.
   - Under the *reading* heading, take note of the assigned reading and <u>schedule time</u> to do the reading and exercises this week.
   - Under *Activities*:
     - Introduce yourself on the class Discord server.
     - Take note of the due dates for the rest of the activities and <u>schedule time</u> to complete them.

### Class Meetings and Office Hours

Class times, office hours, and Zoom links are in the [Syllabus](CS213_Syllabus.md). You can also find the Zoom links, along with the lecture recordings, in the *Zoom Pro* app in our Canvas course: click *Zoom Pro* in the course navigation menu on the left side of the course.

Come see me during office hours&mdash;drop in! No appointment needed. Come get help with assignments, discuss programming and AI, or just to say "hi". If you would like to meet at another time you can message me to make an appointment.

## Basic Technology and Computer Skills

### Software You Will Need

Install the software in this list, or make sure that what you already have is up to date and working:

- [Visual Studio Code](https://code.visualstudio.com), for writing Python code. To update it, choose *Check for Updates* from the *Help* menu (Windows) or the *Code* menu (macOS).
- [uv](https://docs.astral.sh/uv/getting-started/installation/), for managing Python projects, their packages, and Python itself. The CS 212 notes have [instructions for installing uv](https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/CS212-Unit02-5-PythonProjects.html#install-uv).
- Python 3.13 or newer. You can use `uv` to install it, as shown below.
- [LM Studio](https://lmstudio.ai/download), a free program that downloads and runs LLMs on your own computer. It includes [llama.cpp](https://github.com/ggml-org/llama.cpp), the software that runs the models. Be sure to choose LM Studio, not *LM Studio Bionic*, which is a different app on the same page. You will use it in the first week, for Lab 1, and can install it as part of the lab.
- [Discord](https://discord.com/), for class communication and collaboration with your team. There is an invitation to the class Discord server on Canvas.
- [Zoom](https://zoom.us/), for participating in class or office hours remotely.
- A web browser, a PDF reader, a media player, and office software such as Microsoft Office 365, Google Docs, or LibreOffice.

You will also need a [GitHub](https://github.com/) account. If you haven't done it yet, sign up for the free student benefits at [GitHub Education](https://github.com/education). If you have an account with an LLM API service such as [OpenRouter](https://openrouter.ai/), sign in and make sure that your account and API key still work.

To check `uv` and Python, open a terminal and run these commands. Run them outside of any project folder, because an existing project may use an older version of Python. Each command should print a version number.

```
uv --version
uv run python --version
```

If your Python version is older than 3.13, install a newer one. It won't replace the version you already have.

```
uv python install 3.13
```

Then check that `uv` can find it:

```
uv run --python 3.13 python --version
```

Other software may be needed for topics later in the term. The lab instructions will tell you what to install.

#### Computer Requirements for LM Studio

<u>Check your computer now</u> so there are no surprises in the first week. You need:

- One of these computers:
  - Windows 10 or newer, or Linux, with an x64 processor that supports AVX2. Most Intel processors made since 2013 and AMD processors made since 2015 do. Windows computers with an ARM64 processor will also work.
  - A Mac with Apple Silicon (M1 or newer) and macOS 14 or newer. LM Studio doesn't run on Intel Macs.
- At least 8 GB of memory (RAM). 16 GB is better.
- About 15 GB of free disk space.

You do not need a powerful computer or a GPU. A small model runs on an ordinary laptop, just more slowly. LM Studio's website recommends 16 GB of RAM and a GPU, but you can do the lab without them. The instructions for the lab on running local models explains how to [install LM Studio and choose a model](Labs/Lab01-LocalLLM/CS213-Lab01-LocalModels.md#part-1-install-lm-studio-and-two-models) that fits your computer's memory.

For that lab, you will download LM Studio and two models, 6 to 8 GB in all. This can take an hour or more on a slow connection, so start early, or plan to do the download on campus.

If your computer can't run LM Studio, <u>contact your instructor early in the first week</u> to arrange to borrow a laptop computer from the CIT department.

### Free and Discounted Software for Students

None of the software provided in these offers is required for this class, but you may want to take advantage of the free and discounted software offers.

- [Google Gemini for Students](https://gemini.google/students/): College students can sign up for a free one-year subscription to Google One AI Premium (Gemini Pro plan).
- [Azure Dev Tools for Teaching](https://signup.azure.com/studentverification?offerType=3) (previously known as Microsoft Imagine Premium, Dream Spark, and MSDNAA) is a subscription-based offering, paid for by the LCC CIT department, providing access to professional development and design tools, software, and services from Microsoft.
- [Microsoft Office 365](https://help.lanecc.edu/TDClient/389/Portal/KB/ArticleDet?ID=5328): LCC students and staff can get a free subscription to Office 365, which includes Microsoft Word, Excel, PowerPoint, Access, and more.
- [On The Hub](https://lanecc.onthehub.com/WebStore/ProductsByMajorVersionList.aspx?cmi_mnuMain=f189368a-f0a6-e811-8109-000d3af41938) has partnered with Microsoft, Adobe, IBM, Symantec, VMware and other software publishers to offer discounted and free software for students and faculty.

### Skills You Will Need

This course builds on what you learned in CS 212. You should be able to do the things in this table. If you are out of practice, use the links to review.

| Skill | Review |
| --- | --- |
| Write Python programs that use functions, lists, dictionaries, and files | <a href="https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/PythonCrashCourse.html" target="_blank">Python Crash Course</a> |
| Make a Python project and add packages to it with `uv` | <a href="https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/CS212-Unit02-5-PythonProjects.html" target="_blank">Python Projects</a> |
| Use an AI assistant to help you write code, and check its work | <a href="https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/CS212-Unit07-2-AI-AssistedCoding.html" target="_blank">AI-Assisted Coding</a> |
| Call an LLM from a Python program, and keep your API key out of your code | <a href="https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/CS212-Unit08-1-ChatCompletionAPI.html" target="_blank">Chat Completion API</a> |
| Write code to implement and/or use an MCP server and client | <a href="https://lcc-cit.github.io/CS212-CourseMaterials/LectureNotes/CS212-Unit09-1-MCP.html" target="_blank">Model Context Protocol</a> |

You will use `uv` and run a Python program that calls an LLM in Lab 1, so review those two skills first.

## Course Structure

If you took CS 212, the structure of this course will be familiar. It is broken into topical weekly modules. The weeks start on Monday and end on Sunday. Weeks 1–4 and 6–9 are each broken into four sections: Objectives, Reading, Lecture Notes and Activities.

### Overview, Announcements and Objectives 

There is an overview and announcements page for each week that includes a set of learning objectives that are helpful to read before starting your work for the week.

### Reading

Links to the online reading required for the week will be listed here.

### Activities

Activities include lab assignments, peer/code reviews, reading quizzes, and a term project, all of which have due dates. See the [Syllabus](CS213_Syllabus.md#assessment-and-grading) for points and quiz rules.

#### Lab assignments

Labs are hands-on assignments. The [course schedule](CS213_Syllabus.md#course-schedule) shows when each one starts.

#### Lab Partners

Each of you will be assigned to a team with one or two lab partners on Canvas. Everyone does the same lab assignment, so you and your lab partners will be reviewing solutions to a lab you've done too. That's why you should <u>share your lab work only after it's complete</u>. It can still have bugs. Finding them is what the review is for. You can help each other before then, but don't share your solution.

#### Getting and Giving a Peer/Code Review

Some labs will have a code review and others will have a peer review. Both work much like code reviews did in CS 212, but everyone does the same version of the lab, and a beta version has to be complete before you share it. The syllabus lists the [due dates](CS213_Syllabus.md#weekly-learning-activities) for each step. For each lab that has a review:

1. Beta version: Finish the whole lab, and then share it in your team's Discord channel. It should be complete, but it doesn't have to be free of bugs.
2. Peer/code review: Check your lab partner's work and complete the "Beta" column of the review form. Share the review in your team's Discord channel and submit it on Canvas.
3. Production version: Revise your own work, and fill out the "Prod." column of the review you received. Submit the production version of your lab work and the completed form on Canvas.

If the lab is a coding assignment, share and submit it as a link to a GitHub repository, not as a zip file. Put the completed review form in the repository. If the repository is private, add your lab partner and instructor as collaborators. Never put an API key or a `.env` file in a repository.

#### What to Do If Something Goes Wrong

- Q: What if my lab partner didn’t post a beta version for me to review?

  A: Communicate with them and find out when they will have a beta version ready. Remind them that a beta version has to be complete, but it can still have bugs. Review their work for them when they send it. As long as you review your partner’s work before the due date for the final version, your review won’t be counted late.

- Q: What if I have already communicated with my lab partner and they haven’t responded or they have said they won’t be posting a beta version anytime soon?

  A: You can do a peer/code review for someone else. Or, you can post an offer in the Discord discussion channel to see if anyone wants an additional review of their most recent lab.

- Q: What if my lab partner didn’t send me a peer/code review by the deadline?

  A: You can ask someone else to give you a review, or as long as you have already posted your beta version, you can review your own work and put a note in the comments section saying your partner didn't give you a review by the deadline.

#### Additional Questions

- Q: Can I do a peer/code review for someone else in addition to my lab partner?

  A: Sure, it is good experience for you and helpful for the other person. Both of you should finish the lab before you share your work.

- Q: Can I get more than one peer/code review for a particular lab?

  A: Sure, it’s fine for someone else, in addition to your lab partner, to review your work. Both of you should finish the lab before you share your work.

## Online Course Communication

All course communication (via e-mail, Discord, Canvas Inbox, discussion forums, video chat, etc.) should be clear, concise, and respectful. Do your best to use complete sentences with standard spelling, grammar and punctuation.

<a href="https://coursedesign.colostate.edu/obj/corerulesnet.html" target="_blank">The Core Rules of Netiquette</a>, adapted by Colorado State University from Virginia Shea's book *Netiquette*, is a guide to respectful and constructive communication online.

We will be using Discord for communication and collaboration in this class. See the *Discord* page in the *Start Here* module on Canvas for an invitation link to the class Discord server. Questions about the course should be posted on Discord in the *Discussion* channel. Questions that relate specifically to you, such as grades or extensions, should be sent to your instructor via e-mail or Canvas Inbox. E-mails to your instructor or e-mails to another department regarding support issues should include your course number and section (online vs. hybrid/in person).

Course announcements will be posted by the instructor on Canvas Announcements and on the Discord *Announcements* channel. Students are expected to check for announcements regularly (at least every class day). Any questions about announcements can be posted on the Discord *Discussion* channel.

## Canvas Support

Help links can be found by clicking on the *Help* icon in the global navigation menu on the left side of Canvas. Canvas support is available 24/7 via live chat or phone, along with self-help Canvas Guides.

Support information and technical assistance from LCC's Student Help Desk (SHeD) is also available at <a href="https://support.lanecc.edu" target="_blank">support.lanecc.edu</a> or <a href="https://library.lanecc.edu/shed" target="_blank">library.lanecc.edu/shed</a>.




---

<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming 2 Course Materials by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time>, are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 

---

