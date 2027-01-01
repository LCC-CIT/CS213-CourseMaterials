---
title: Final Study Guide
description: A short study guide covering weeks 1 through 10 of CS 213.
keywords: final, study guide, cheat sheet
author: Brian Bird
---

**CS 213, AI Programming 2**

<h1>CS 213 Final Study Guide</h1>

[TOC]

The final covers weeks 1&ndash;10. <!-- TODO: confirm --> It's closed book, but you may bring one 8&frac12; &times; 11 sheet of notes. You can use this guide as a starting point for your sheet. Weeks 1&ndash;4 are only summarized here, so review the [Midterm Study Guide](CS213-MidtermStudyGuide.md) too.

## Weeks 1&ndash;4 in Brief

| Topic | Be able to |
|---|---|
| Local models | compare local and cloud; estimate file size (billions of parameters &times; bits &divide; 8) and top speed (memory speed &divide; model size); read a model's name |
| Coding agents | explain the agent loop, context, permissions, hooks, and subagents; say why characterization tests come first |
| Local inference in an app | handle local server problems; use streaming; get valid data with a JSON schema, and say why you still check it |
| Tool use | write the tool-calling loop; return a result for every `tool_call_id`; validate arguments |
| MCP | tell tools, resources, and prompts apart; choose stdio or Streamable HTTP |

*Sources: [Midterm Study Guide](CS213-MidtermStudyGuide.md)*

## AI Code Review

- *Layered review*: author checks &rarr; automated checks in CI &rarr; AI first pass &rarr; human review. The AI *comments*, and the human *approves*.

| Layer | Good at | Not good at |
|---|---|---|
| Tests and linters | catching the same problems every time | anything nobody wrote a test or rule for |
| AI reviewer | logic errors, edge cases, missing error handling | what users need, design trade-offs, knowing when it's wrong |
| Human reviewer | design, requirements, judgment | reading every line of a large change carefully |

- Sort each finding: real problem, real but low value, *false positive*, or outside this change.
- Good review instructions are short and specific, and say what <u>not</u> to flag.
- Risks: *rubber-stamping* (approving without checking), noise, a model missing its own mistakes, prompt injection, and sending private code to the cloud. A review with no findings doesn't prove that the code is correct.

*Sources: [AI Code Review](CS213-Unit05-3-AiCodeReview.md)*

## Model Routers

- A *router* looks at each request and chooses a model for it. Most requests are easy, so a small model can handle them, and only the hard ones need a large one.
- *Routing* picks the best model. *Fallback* tries another model when the first one fails. *Load balancing* spreads requests over several copies.

| Way to decide | How it works | Watch out for |
|---|---|---|
| Rules | keywords, length, or kind of task | fast and predictable, but easy to fool |
| Trained classifier | predicts which model will do well (RouteLLM) | needs training data |
| Small LLM | asks a small model to choose | adds time to every request |
| *Cascade* | tries a small model, and moves up if the answer isn't good enough | hard requests use more than one model; you need a way to check answers |

- LiteLLM: one API for many providers, with routing and fallbacks. OpenRouter's Auto Router chooses a model for you.
- Privacy rule: private requests never leave the computer, <u>even when the local model fails</u>.

```python
def route(messages, private):
    models = [LOCAL] if private else [LOCAL, CLOUD]
    for model in models:               # the fallback order
        try:
            return ask(model, messages), model
        except ConnectionError:
            continue
    return None, None                  # nothing could answer
```

- Measure quality, cost, and speed on a test set, and compare with always using one model. Log which model answered.
- Cost = input tokens &times; input price + output tokens &times; output price. Prices are per million tokens: 3,000 in at $0.50 and 500 out at $2.00 = $0.0015 + $0.0010 = $0.0025.

*Sources: [Model Routers](CS213-Unit06-1-ModelRouters.md), [Building a Router](CS213-Unit06-2-BuildingARouter.md)*

## Retrieval-Augmented Generation (RAG)

- *RAG* finds text related to the question and adds it to the prompt, so a model can answer from private or recent documents it wasn't trained on.
- Why not paste in everything? Context limits, cost, and speed.
- *Indexing* (done ahead of time): split documents into *chunks* &rarr; make embeddings &rarr; store them.
- *Answering* (each question): embed the question &rarr; find similar chunks &rarr; add them to the prompt &rarr; answer with citations.
- *Embedding*: a list of numbers that represents the meaning of a text. Similar meanings are close together. Use the same embedding model for the documents and the questions.
- *Cosine similarity* compares the directions of two embeddings. Near 1 means similar, and near 0 means unrelated.
- *Vector database* (such as Chroma): stores embeddings and finds the closest ones.

```python
collection.add(ids=ids, documents=chunks, embeddings=embed(chunks))

found = collection.query(query_embeddings=embed([question]),
                         n_results=3)
sources = "\n\n".join(found["documents"][0])
messages = [
    {"role": "system", "content": "Answer using only the sources. "
     "If they don't have the answer, say so."},
    {"role": "user", "content": f"{sources}\n\nQuestion: {question}"}]
```

- Chunks that are too small lose their context. Chunks that are too big mix topics and fill the prompt. *Overlap* repeats some text, so an idea isn't cut in half.
- *Hit rate* = questions where the right chunk was retrieved &divide; all test questions. 18 of 20 = 90%.
- Find the cause of a wrong answer: if the right chunk wasn't retrieved, it's a retrieval problem. If it was, it's an answer problem.
- Improvements: change the chunk size or number of results, *hybrid search* (keywords plus embeddings), or *reranking* (a second model reorders the results).
- Retrieved text is data, not instructions. It can contain a prompt injection.

*Sources: [Retrieval-Augmented Generation](CS213-Unit07-1-RAG.md), [Building a RAG Pipeline](CS213-Unit07-2-BuildingRAG.md)*

## Fine-Tuning

*Fine-tuning* trains an existing model further on your own examples, which changes its weights.

| Use | When |
|---|---|
| Prompting | first, because it's the cheapest |
| RAG | the model needs facts from your documents, especially ones that change |
| Fine-tuning | you need a consistent style, format, or task, or a small model that does one job well |

| Method | What it trains | Memory |
|---|---|---|
| Full | every weight | most |
| *LoRA* | small *adapter* matrices; the original weights are frozen | much less |
| *QLoRA* | LoRA adapters on a 4-bit quantized model | least |

- LoRA's *rank* (`r`) sets the size of the adapters. For a 1,000 &times; 1,000 layer with `r=8`, LoRA trains 8 &times; (1,000 + 1,000) = 16,000 numbers instead of 1,000,000.
- Steps: pick a model &rarr; prepare the data &rarr; train adapters &rarr; evaluate &rarr; *merge* the adapters into the model and export it (GGUF for LM Studio).
- Tools: Hugging Face Transformers, PEFT (LoRA), and TRL (training). Unsloth is faster and uses less memory. MLX LM is for Apple Silicon.

```python
from peft import LoraConfig
config = LoraConfig(r=16, lora_alpha=32, task_type="CAUSAL_LM",
                    target_modules=["q_proj", "v_proj"])
```

- Data: chat-format examples with the answers you want. Quality matters more than quantity. *Training set* teaches, *validation set* checks progress during training, and *test set* is only for the final comparison.
- Settings: *learning rate* (size of each change), *epochs* (passes through the data), *batch size* (examples at a time), and rank.
- *Overfitting*: the model memorizes the examples. Training loss keeps falling while validation loss rises. Use fewer epochs or more varied data.
- Compare with the original model on the test set, and check that other abilities didn't get worse.
- Ethics: your right to use the data, bias in the examples, and losing the model's safety training.

*Sources: [Introduction to Fine-Tuning](CS213-Unit08-1-FineTuning.md), [The Fine-Tuning Workflow](CS213-Unit08-2-FineTuningWorkflow.md)*

## Quantization

- *Quantization* stores weights with fewer bits. The file is smaller and usually runs faster, with some loss of quality.

| Format | Bits | Notes |
|---|---|---|
| FP32 | 32 | full precision |
| FP16 | 16 | half precision; smaller range than FP32 |
| BF16 | 16 | same range as FP32, but less precise; common for training |
| INT8, INT4 | 8, 4 | whole numbers that need a *scale* |

- Each block of weights shares one scale: code = round(weight &divide; scale), and restored weight = code &times; scale. With a scale of 0.1, 0.32 is stored as 3 and restored as 0.3. The difference is the quantization error.
- Small blocks are more accurate but need more scales. Some weights matter more than others, so mixed formats give those more bits.

| Method | Use |
|---|---|
| GGUF *k-quants* (`Q4_K_M`, `Q5_K_M`, `Q8_0`\*) | llama.cpp, LM Studio; CPU or GPU |
| *Importance matrix* (imatrix) | uses sample text to find which weights to protect |
| GPTQ, AWQ | GPU inference |
| MLX | Apple Silicon |
| *Quantization-aware training* | the model is trained to work well after quantization |

\* `Q8_0` is a simpler GGUF format, not a k-quant.

With llama.cpp: convert the model to a 16-bit GGUF file, quantize it, and compare.

```bash
python convert_hf_to_gguf.py my-model --outfile model-f16.gguf --outtype f16
llama-quantize model-f16.gguf model-q4.gguf Q4_K_M
llama-bench -m model-q4.gguf                    # speed
llama-perplexity -m model-q4.gguf -f test.txt   # quality
```

- *Perplexity* measures how surprised a model is by real text. Lower is better. Only compare versions of the same model on the same text, and test with your own questions too.
- Always quantize from the 16-bit file, not from a file that's already quantized.
- A larger model at 4 bits usually beats a smaller model at 16 bits that uses the same memory. Quality drops quickly below about 4 bits.

*Sources: [How Quantization Works](CS213-Unit09-1-Quantization.md), [Quantizing a Model with llama.cpp](CS213-Unit09-2-QuantizingWithLlamaCpp.md)*

## Current Topics

- *Decision model* (such as Jev): makes a structured decision instead of writing text. You send data and typed questions: yes or no, a choice from a list, or a score.
- It answers in one pass, so it's fast. It can't explain its answers or reason in several steps, and it can still choose the wrong answer.
- *Calibrated* probabilities match reality: of the decisions it gives 80%, about 80% are right. An app can act when the probability is high, and ask a person when it isn't.

| | Classical classifier | Decision model | LLM |
|---|---|---|---|
| Needs your training data | yes | no | no |
| Output | a label, often with a probability | a structured answer with probabilities | any text |
| Explains or reasons | no | no | yes, but it can be wrong |

- *Agent harness*: the program around the model that runs the agent loop. Its parts are tools, memory, permissions, context management, and subagents.
- Ethics: who is responsible when an agent makes a mistake, and decisions about people that nobody can explain.

*Sources: [Current Topics in AI Programming](CS213-Unit10-1-CurrentTopics.md)*

## Distillation (Optional Topic)

<!-- TODO: remove this section if distillation won't be on the final -->

- A large *teacher* model trains a small *student* model to do one job.
- *Response-based*: the student is fine-tuned on answers the teacher wrote. *Logit-based*: it learns the teacher's probabilities for each token. *On-policy*: the student writes answers, and the teacher scores them.
- Steps: choose the task and models &rarr; have the teacher answer prompts &rarr; filter out bad answers &rarr; fine-tune the student &rarr; compare.
- Check the license and terms of service. Many companies don't allow training other models on their model's output. The student also copies the teacher's mistakes.

| | What changes |
|---|---|
| Fine-tuning | same model, trained on examples you supply |
| Distillation | a smaller model, trained on a bigger model's output |
| Quantization | same model, with fewer bits for each weight |

*Sources: [Model Distillation](CS213-Unit10-3-Distillation.md)*

## Check Yourself

1. An AI reviewer finds no problems in a pull request. Why should a person still review it?
2. A private request goes to your router, and the local model isn't running. What should the router do?
3. A request uses 10,000 input tokens at $0.20 per million and 1,000 output tokens at $1.00 per million. What does it cost?
4. Your RAG chatbot gives a wrong answer. What do you check first, and why?
5. Would you use prompting, RAG, or fine-tuning for each of these? (a) Answering questions about a handbook that changes every month. (b) Writing thousands of product tags in one exact format with a small, fast model.
6. Training loss keeps going down, but validation loss starts going up. What is happening, and what could you do?
7. A 7-billion-parameter model is stored with 16 bits per weight. How big is it? How big is it at 4.9 bits?
8. A block of weights has a scale of 0.05. How is the weight 0.23 stored, and what value do you get back?
9. Two versions of a model have perplexities of 8.1 and 9.4 on the same text. Which is better?
10. You need to sort 100,000 messages into five categories, and know how sure each decision is. Why might a decision model fit better than an LLM?

<details>
<summary>Answers</summary>
<ol>
<li>The AI can miss problems, and it doesn't know whether the design is right or what the users need. A person is responsible for approving the change.</li>
<li>Report that it can't answer, or wait and try the local model again. It must not send the request to the cloud.</li>
<li>$0.002 + $0.001 = $0.003.</li>
<li>Whether the right chunk was retrieved. That tells you whether to fix the search, or the prompt and the chat model.</li>
<li>(a) RAG, because you can update the documents without training. (b) Fine-tuning, because it's one task with a consistent format. Try prompting first.</li>
<li>Overfitting. Use fewer epochs, or more varied examples.</li>
<li>7 &times; 16 &divide; 8 = 14 GB. 7 &times; 4.9 &divide; 8 = about 4.3 GB.</li>
<li>0.23 &divide; 0.05 = 4.6, which rounds to 5. The restored value is 5 &times; 0.05 = 0.25.</li>
<li>The one with 8.1, because lower perplexity is better.</li>
<li>It's faster and cheaper for simple decisions, its answers always fit the categories, and it gives calibrated probabilities. You don't need written text or reasoning.</li>
</ol>
</details>



*Drafted using Claude Opus 5.6*

---

<a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank"><img src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" alt="Creative Commons License"></a> AI Programming 2 Course Materials by <a href="https://profbird.dev" target="_blank">Brian Bird</a>, written in <time>2027</time> are licensed under a <a href="http://creativecommons.org/licenses/by-sa/4.0/" target="_blank">Creative Commons Attribution-ShareAlike 4.0 International License</a>.

---
