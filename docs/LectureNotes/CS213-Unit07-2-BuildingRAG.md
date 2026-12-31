---
title: Building a RAG Pipeline
description: How to build and test a RAG app with a local embedding model, a vector database, and a local chat model.
keywords: RAG, Chroma, embeddings, retrieval, evaluation, local model
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Building a RAG Pipeline</h1>



<h2>Contents</h2>

[TOC]

*Outline: these notes are an outline to be filled in.*

## Code Walkthrough

- Loading and chunking documents
- Making embeddings with a local model through the local server
- Storing and searching chunks in Chroma
- Building the prompt from the retrieved chunks
- Answering with a local chat model, with citations

## Testing Retrieval

- A small set of questions with known answers
- Did it retrieve the right chunk? Measuring hit rate
- Separating retrieval problems from answer problems

## Making It Better

- Changing chunk size and the number of chunks retrieved
- Hybrid search: keywords plus embeddings
- Reranking
- Telling the model to say when the answer isn't in the documents

## Demo

- Live demo: a RAG chatbot for the CS 213 syllabus

## References

- <a href="https://docs.trychroma.com/docs/overview/introduction" target="_blank">Chroma documentation</a>
- <a href="https://docs.ollama.com/capabilities/embeddings" target="_blank">Embeddings</a>&mdash;Ollama
- <a href="https://lmstudio.ai/docs/developer/openai-compat/embeddings" target="_blank">Embeddings</a>&mdash;LM Studio
- <a href="https://www.sbert.net/" target="_blank">Sentence Transformers documentation</a>


*Note: Parts of this document were drafted with assistance from Claude.*


---



<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming 2 Course Materials by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time> are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 
