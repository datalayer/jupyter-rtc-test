"""A small seeded generator (mulberry32), the same in Python and in TypeScript.

`src/bench/rng.ts` implements the same arithmetic, so a scenario with a seed
issues the same operations in both runtimes.
"""

from __future__ import annotations

_MASK = 0xFFFFFFFF

# ASCII only: a character is one index unit in every library and runtime.
ALPHABET = "abcdefghijklmnopqrstuvwxyz0123456789 \n"


def stream_seed(seed: int, stream: int) -> int:
    """The seed of an independent stream (one per client) of a run."""
    return (seed * 0x9E3779B1 + stream * 0x85EBCA6B + 1) & _MASK


class Rng:
    __slots__ = ("state",)

    def __init__(self, seed: int):
        self.state = seed & _MASK

    def u32(self) -> int:
        self.state = (self.state + 0x6D2B79F5) & _MASK
        t = self.state
        t = ((t ^ (t >> 15)) * (t | 1)) & _MASK
        t ^= (t + (((t ^ (t >> 7)) * (t | 61)) & _MASK)) & _MASK
        return (t ^ (t >> 14)) & _MASK

    def below(self, bound: int) -> int:
        """An integer in [0, bound)."""
        return self.u32() % bound

    def chance(self, probability: float) -> bool:
        return self.u32() < probability * 4294967296.0

    def text(self, length: int) -> str:
        size = len(ALPHABET)
        return "".join(ALPHABET[self.u32() % size] for _ in range(length))
