# Requirements: Garden Handbook

A program that answers questions about a community garden's handbook. The handbook was written for this example. The program searches by meaning and by keyword, combines the two, and answers with a local model that cites its sources.

## Concepts It Illustrates

From [Retrieval-Augmented Generation](../../LectureNotes/CS213-Unit07-1-RAG.md) and [Building a RAG Pipeline](../../LectureNotes/CS213-Unit07-2-BuildingRAG.md):

- Chunking by heading
- Embeddings from a local model, stored in Chroma
- Hybrid search
- Answers with citations, and saying when the answer isn't in the documents
- Measuring retrieval separately from the answers

## How It Compares with Lab 6

| | **[Lab 6](../../Labs/Lab06-RAG/CS213-Lab06-RAG.md)** | **This example** |
| --- | --- | --- |
| Documents | You choose | A short handbook in four Markdown files |
| Chunks | Your choice of size | One for each section |
| Search | By meaning | By meaning, by keyword, and both |
| The improvement you measure | One setting, such as chunk size | The search method |

## Functional Requirements

1. Each section of a Markdown file is one chunk. A section that's too long is split at the end of a sentence.
2. Each chunk includes its file's title and its section's heading.
3. Embeddings come from a local server, and are saved in a Chroma database in the `index` folder.
4. The user can search by meaning, by keyword, or with both. Both is the default.
5. The model gets the best three chunks with the question, and cites them by number.
6. If the chunks don't have the answer, the program says *The handbook doesn't say.*
7. After each answer, the program lists the chunks it used and shows which ones were cited.
8. The `test` command runs the questions in `questions.json` with each search method. It shows how often the right section was first, how often it was in the results, and which questions missed.

## Acceptance Criteria

- Every source named in `questions.json` is a real section of the handbook.
- A citation to a source that doesn't exist is ignored.
- Searching for "G-2" by keyword finds the section about form G-2.
- The tests run without a model.

## Out of Scope

- PDF or Word files
- Follow-up questions
- Reranking
