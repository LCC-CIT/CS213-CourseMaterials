"""Block quantization, written out step by step.

This is the basic idea behind llama.cpp's formats: split the weights into small blocks, and
store each block as small whole numbers and one scale. The real formats add more tricks.
"""

from dataclasses import dataclass

import numpy as np

SCALE_BITS = 16  # Each block's scale is stored as a 16-bit number.


@dataclass
class Quantized:
    codes: np.ndarray  # whole numbers, one row for each block
    scales: np.ndarray  # one for each block
    shape: tuple  # the shape of the original weights
    bits: int

    @property
    def size_in_bits(self) -> int:
        """The size if the codes were packed tightly. (NumPy uses 8 bits for each one.)"""
        weights = int(np.prod(self.shape))
        return weights * self.bits + len(self.scales) * SCALE_BITS


def quantize(weights: np.ndarray, bits: int, block_size: int = 32) -> Quantized:
    """Turn weights into whole numbers that fit in this many bits."""
    flat = weights.ravel()
    padding = -len(flat) % block_size
    blocks = np.pad(flat, (0, padding)).reshape(-1, block_size)

    # 4 bits can hold 16 different numbers. Use -7 to 7, so that zero is exactly zero.
    largest_code = 2 ** (bits - 1) - 1
    largest_weight = np.abs(blocks).max(axis=1)
    scales = np.where(largest_weight > 0, largest_weight / largest_code, 1).astype(np.float16)
    # A tiny scale can round down to zero in 16 bits, and we can't divide by zero.
    scales = np.maximum(scales, np.finfo(np.float16).tiny)
    codes = np.round(blocks / scales[:, None])
    codes = np.clip(codes, -largest_code, largest_code).astype(np.int8)
    return Quantized(codes, scales, weights.shape, bits)


def restore(q: Quantized) -> np.ndarray:
    """Get the weights back. They're close to the originals, but not the same."""
    blocks = q.codes * q.scales[:, None].astype(np.float32)
    return blocks.ravel()[: int(np.prod(q.shape))].reshape(q.shape)


def average_error(weights: np.ndarray, q: Quantized) -> float:
    """Root mean square error, as a share of the typical size of a weight."""
    error = np.sqrt(np.mean((weights - restore(q)) ** 2))
    return float(error / np.sqrt(np.mean(weights**2)))
