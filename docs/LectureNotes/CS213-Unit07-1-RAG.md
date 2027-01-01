---
title: Retrieval-Augmented Generation
description: "How RAG gives an LLM access to your own documents: embeddings, vector databases, chunking, and retrieval."
keywords: RAG, retrieval-augmented generation, embeddings, vector database, chunking, semantic search
generator: Typora
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>Retrieval-Augmented Generation (RAG)</h1>



<h2>Contents</h2>

[TOC]

*Outline: these notes are an outline to be filled in.*

## The Problem RAG Solves

- Models don't know your private or recent documents
- Why not paste everything into the prompt? Context limits, cost, and speed
- RAG vs. fine-tuning: a preview of week 8

## How RAG Works

- Indexing: split documents into chunks, make embeddings, store them
- Answering: embed the question, find similar chunks, add them to the prompt
- Diagram of the pipeline <!-- TODO: Mermaid diagram -->

## Embeddings

- Text as a list of numbers, where similar meanings are close together
- Cosine similarity
- Embedding models you can run locally

## Vector Databases

- Storing and searching embeddings
- Chroma and other options

## Chunking

- Chunk size and overlap
- Splitting by paragraph, heading, or tokens

## Social and Ethical Issues

- Privacy of the documents you index
- Citing sources so users can check answers
- When retrieved text tries to give the model instructions

## References

- <a href="https://arxiv.org/abs/2005.11401" target="_blank">Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks</a>&mdash;Lewis et al., 2020
- <a href="https://docs.trychroma.com/docs/overview/introduction" target="_blank">Chroma documentation</a>
- <a href="https://www.ibm.com/think/topics/retrieval-augmented-generation" target="_blank">What is RAG?</a>&mdash;IBM


*Note: Parts of this document were drafted with assistance from Claude.*


---



<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming 2 Course Materials by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2026</time> are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>. 
