import numpy as np
import pytest

import network
from quantize import average_error, quantize, restore

WEIGHTS = np.random.default_rng(0).normal(size=(40, 25)).astype(np.float32)


def test_a_small_example_by_hand():
    q = quantize(np.array([0.7, -0.31, 0.0, 0.12], dtype=np.float32), bits=4, block_size=4)
    assert q.scales[0] == pytest.approx(0.1, abs=0.001)  # 0.7 / 7
    assert q.codes.tolist() == [[7, -3, 0, 1]]


@pytest.mark.parametrize("bits", [2, 4, 8])
def test_codes_fit_in_the_number_of_bits(bits):
    assert np.abs(quantize(WEIGHTS, bits).codes).max() <= 2 ** (bits - 1) - 1


def test_restoring_keeps_the_shape():
    assert restore(quantize(WEIGHTS, 4)).shape == WEIGHTS.shape


def test_more_bits_mean_less_error():
    errors = [average_error(WEIGHTS, quantize(WEIGHTS, bits)) for bits in (2, 4, 8)]
    assert errors == sorted(errors, reverse=True)


def test_size_counts_the_scales():
    # 1,000 weights at 4 bits, and 32 blocks with a 16-bit scale for each
    assert quantize(WEIGHTS, 4).size_in_bits == 1000 * 4 + 32 * 16


def test_all_zeros_do_not_cause_an_error():
    assert not restore(quantize(np.zeros(10, dtype=np.float32), 4)).any()


def test_perplexity_of_a_network_that_guesses():
    weights, biases = [np.zeros((4, 10))], [np.zeros(10)]
    x, labels = np.ones((5, 4)), np.array([0, 1, 2, 3, 4])
    assert network.perplexity(weights, biases, x, labels) == pytest.approx(10)
