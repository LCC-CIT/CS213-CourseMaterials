# Requirements: Quantize by Hand

A program that quantizes a small neural network with code you can read, and measures what it loses. The network reads handwritten digits. It trains in a few seconds, so there's nothing to download.

## Concepts It Illustrates

From [How Quantization Works](../../LectureNotes/CS213-Unit09-1-Quantization.md) and [Quantizing a Model with llama.cpp](../../LectureNotes/CS213-Unit09-2-QuantizingWithLlamaCpp.md):

- Storing a block of weights as small whole numbers with a shared scale
- File size, error, accuracy, and perplexity
- Why some weights matter more than others

## How It Compares with Lab 8

| | **[Lab 8](../../Labs/Lab08-Quantization/CS213-Lab08-Quantization.md)** | **This example** |
| --- | --- | --- |
| Model | An LLM | A network with 6,464 weights |
| Who does the work | `llama-quantize` | About 20 lines of Python |
| Question | Which version should I use? | What happens to the weights? |
| Speed | Measured | Not measured. NumPy doesn't run faster with fewer bits |

## Functional Requirements

1. The program trains a small network on the digits that come with scikit-learn.
2. It quantizes the weights in blocks. Each block has one scale, stored in 16 bits.
3. It can use any number of bits from 2 to 8, and any block size.
4. It restores the weights and measures the error, the accuracy, and the perplexity on test images.
5. It counts the size as if the numbers were packed tightly, including the scales.
6. Experiment 1 compares 8, 6, 5, 4, 3, and 2 bits.
7. Experiment 2 compares block sizes.
8. Experiment 3 keeps one layer at 8 bits and the others at 2 bits, to find out which layer matters most.

## Acceptance Criteria

- Zero is still exactly zero after quantizing.
- More bits always mean less error.
- A block of zeros doesn't cause an error.
- All three experiments finish in less than a minute on a laptop.

## Out of Scope

- The details of llama.cpp's own formats, such as Q4_K_M
- Quantizing an LLM. Lab 8 does that.
