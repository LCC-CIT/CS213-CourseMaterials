"""A small neural network that reads handwritten digits. It trains in a few seconds."""

import numpy as np
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier


def train():
    """Returns the weights, the biases, and the test images with their labels."""
    images, labels = load_digits(return_X_y=True)  # 1,797 images that come with scikit-learn
    images = images / 16  # Pixels go from 0 to 16.
    train_x, test_x, train_y, test_y = train_test_split(
        images, labels, test_size=0.3, random_state=0, stratify=labels
    )
    model = MLPClassifier(hidden_layer_sizes=(64, 32), max_iter=400, random_state=0)
    model.fit(train_x, train_y)
    weights = [w.astype(np.float32) for w in model.coefs_]
    biases = [b.astype(np.float32) for b in model.intercepts_]
    return weights, biases, test_x.astype(np.float32), test_y


def run(weights, biases, x):
    """Inference: multiply by the weights, add the biases, and repeat for each layer."""
    for layer, (w, b) in enumerate(zip(weights, biases, strict=True)):
        x = x @ w + b
        if layer < len(weights) - 1:
            x = np.maximum(x, 0)  # ReLU
    return x


def accuracy(weights, biases, x, labels) -> float:
    return float(np.mean(run(weights, biases, x).argmax(axis=1) == labels))


def perplexity(weights, biases, x, labels) -> float:
    """How surprised the network is by the right answers. 1 is perfect, and 10 is guessing.

    For an LLM, the "right answer" is the next token in a text.
    """
    scores = run(weights, biases, x)
    scores = scores - scores.max(axis=1, keepdims=True)
    log_odds = scores - np.log(np.exp(scores).sum(axis=1, keepdims=True))
    return float(np.exp(-log_odds[np.arange(len(labels)), labels].mean()))
