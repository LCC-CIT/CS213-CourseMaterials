---
title: "Lab 6: Retrieval-Augmented Generation"
description: Build a RAG app that uses LM Studio's server for embeddings and answers, with chunking and search written in Python.
keywords: RAG, embeddings, vector database, Chroma, LM Studio, local model
material: Lab Instructions
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Lab 6: Retrieval-Augmented Generation</h1>

<h2>Lab Instructions</h2>

[TOC]

*Outline: these instructions are an outline to be filled in.*

## Objectives

By the end of this lab you will be able to:

- Split documents into chunks and make embeddings with a local model.
- Store and search embeddings in a vector database.
- Answer questions using the retrieved chunks, with citations.
- Measure how well your app retrieves the right chunks.

## Before You Start

- Read the lecture notes, [Retrieval-Augmented Generation](../../LectureNotes/CS213-Unit07-1-RAG.md) and [Building a RAG Pipeline](../../LectureNotes/CS213-Unit07-2-BuildingRAG.md).
- Optional: look at the example for this unit, [Garden Handbook](../../Examples/Unit07-GardenHandbook/README.md). It compares three ways to search a small set of documents.
- Download an embedding model in LM Studio. <!-- TODO: name a tested embedding model -->
- Choose a set of documents. <!-- TODO: provide documents, such as the course materials, or let students choose -->

## Part 1: Try RAG in the App

- Attach a document to a chat in LM Studio and ask about it
- Notice what the app hides: chunking, embeddings, and search

## Part 2: Index Your Documents

- Write the chunking code in Python
- Get embeddings from LM Studio's server
- Store them in Chroma

## Part 3: Answer Questions

- Embed the question and retrieve the closest chunks
- Build the prompt, and answer with a local chat model
- Show which chunks the answer came from
- Have the model say when the answer isn't in the documents

## Part 4: Test and Improve

- Write 10 questions with known answers
- Measure how often the right chunk is retrieved
- Change one setting, such as chunk size, and measure again

## Write Your Report

Put your report in the project's `README.md` file. Outline of the headings:

1. **My Documents and Settings**: documents, chunk size, models
1. **Results**: retrieval hit rate before and after your change
1. **Answer Quality**: good and bad answers, and why
1. **Privacy**: what stays on your computer in your app

## Submitting Your Lab Work on Canvas

This lab follows the weekly cycle in the syllabus:

- **Beta version:** by Saturday, 2/20, finish the whole lab, and then share a link to your GitHub repository in your team's Discord channel. Everyone does the same lab, so <u>don't share your work until it's complete</u>. It can still have bugs.
- **Code review:** fill out the "Beta" column of the [code review form](../CS213_CodeReviewForm.docx) for your lab partner's work, and submit it by Tuesday, 2/23. See [Getting and Giving a Peer/Code Review](../../CS213_GettingStartedGuide.md#getting-and-giving-a-peercode-review) in the Getting Started Guide.
- **Production version:** fill out the "Prod." column of the review you received, and put the form in your repository. Submit a link to the repository by Thursday, 2/25.

Submit a link to your GitHub repository, not a zip file. If the repository is private, add your instructor and lab partner as collaborators. Don't put the `.venv` folder in the repository. Files to include:

- Your indexing and question-answering code
- Your test questions and results
- `README.md` with your report
- `pyproject.toml` and `uv.lock`, made by `uv`

## Grading Criteria

| **Requirement** | **Points** |
| --- | ---: |
| Chunking and embeddings | 8 |
| Retrieval with a vector database | 8 |
| Answers with citations | 8 |
| Testing and one improvement | 8 |
| Report | 8 |
| **Total** | **40** |

## Troubleshooting

| **Problem** | **Try this** |
| --- | --- |
| The embeddings call fails | Check that an embedding model is loaded, and use its exact name. |
| Answers ignore the documents | Print the prompt to check that the chunks are in it. |
| Answers are very slow | Retrieve fewer chunks or use smaller ones. Retrieved text makes the prompt longer. |

## Reference

- <a href="https://lmstudio.ai/docs/developer/openai-compat/embeddings" target="_blank">Embeddings</a>&mdash;LM Studio
- <a href="https://lmstudio.ai/docs/app/basics/rag" target="_blank">Chat with documents</a>&mdash;LM Studio
- <a href="https://docs.trychroma.com/docs/overview/introduction" target="_blank">Chroma documentation</a>


*Parts of this document were drafted using Claude.*

------

<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming lab instructions by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time>, are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 

------------
