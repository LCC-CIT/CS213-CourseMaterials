# Requirements: Needs Reply

A project that distills a local LLM into a tiny decision model. The model decides whether a post on a class forum needs a reply from the instructor. The LLM is the teacher: it labels practice posts. The student learns from those labels and then works by itself.

## Concepts It Illustrates

From [Model Distillation](../../LectureNotes/CS213-Unit10-3-Distillation.md) and [Current Topics](../../LectureNotes/CS213-Unit10-1-CurrentTopics.md):

- Response-based distillation, from a teacher to a student
- Filtering the teacher's answers
- A decision model: it gives a probability, not text
- Decision models compared with LLMs and classical classifiers
- Who is responsible when a model makes decisions about people

## How It Compares with Lab 9

| | **[Lab 9](../../Labs/Lab09-Distillation/CS213-Lab09-Distillation.md)** | **This example** |
| --- | --- | --- |
| Student | A small LLM | A classifier that can't write text |
| Training | LoRA on a workstation | Less than a second on a laptop |
| Filter | Remove answers that are wrong, too long, or off topic | Ask the teacher in two ways, and drop the posts where its answers don't match |
| Output | Text | A probability |

## Functional Requirements

1. A program makes 200 practice posts from sentence patterns. They have no labels.
2. The teacher is asked about each post twice, with the choices in a different order. If the two answers don't match, the post is dropped.
3. The student is trained only on the teacher's labels. No person labels the training posts.
4. The student gives the probability that a post needs a reply.
5. If the student isn't at least 75% sure, it doesn't decide. It hands the post to the teacher or a person.
6. The comparison uses 30 posts that were written and labeled separately. It shows how many each model got right, and the time for each post.

## Acceptance Criteria

- No test post is in the training data.
- The student runs without the server.
- The comparison marks each wrong decision, so that a person can look for a pattern.

## Out of Scope

- Reading posts from a real forum. Those belong to real students, and using them would need permission.
- Writing the replies
