"""Three experiments: fewer bits, bigger blocks, and protecting the weights that matter."""

import numpy as np

import network
from quantize import average_error, quantize, restore


def measure(weights, network_data, bits_for_layers, block_size=32):
    """Quantize each layer with its own number of bits. Returns size, error, and quality."""
    packed = [quantize(w, b, block_size) for w, b in zip(weights, bits_for_layers, strict=True)]
    restored = [restore(q) for q in packed]
    biases, x, labels = network_data
    return {
        "kb": sum(q.size_in_bits for q in packed) / 8 / 1024,
        "error": np.mean([average_error(w, q) for w, q in zip(weights, packed, strict=True)]),
        "accuracy": network.accuracy(restored, biases, x, labels),
        "perplexity": network.perplexity(restored, biases, x, labels),
    }


def show(label, r):
    print(
        f"{label:<22} {r['kb']:>6.1f} KB {r['error']:>7.1%} "
        f"{r['accuracy']:>9.1%} {r['perplexity']:>11.3f}"
    )


def heading(title):
    print(f"\n{title}\n{'':<22} {'Size':>9} {'Error':>7} {'Accuracy':>9} {'Perplexity':>11}")


def main():
    weights, *network_data = network.train()
    count = sum(w.size for w in weights)
    print(f"The network has {count:,} weights in {len(weights)} layers.")

    heading("1. Fewer bits for each weight, in blocks of 32")
    original = {"kb": count * 4 / 1024, "error": 0.0}
    original["accuracy"] = network.accuracy(weights, *network_data)
    original["perplexity"] = network.perplexity(weights, *network_data)
    show("original (32 bits)", original)
    for bits in (8, 6, 5, 4, 3, 2):
        show(f"{bits} bits", measure(weights, network_data, [bits] * len(weights)))

    heading("2. Different block sizes, with 3 bits")
    for block_size in (16, 32, 256, 100_000):
        label = "one scale for a layer" if block_size == 100_000 else f"blocks of {block_size}"
        show(label, measure(weights, network_data, [3] * len(weights), block_size))

    heading("3. All layers at 2 bits, except one at 8 bits")
    for kept in range(len(weights)):
        bits = [8 if layer == kept else 2 for layer in range(len(weights))]
        label = f"layer {kept + 1} at 8 ({weights[kept].size:,})"
        show(label, measure(weights, network_data, bits))


if __name__ == "__main__":
    main()
