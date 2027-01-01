"""Three ways to search: by meaning, by keyword, and both together."""

import math
import re
from collections import Counter

from chunks import Chunk

COMMON = set(
    "a an and are can do does for get how i in is it me my of on or the there this to what "
    "when where which who with you your".split()
)


def words(text: str) -> list[str]:
    return [word for word in re.findall(r"[a-z0-9]+", text.lower()) if word not in COMMON]


class KeywordIndex:
    """Ranks chunks by the words they share with the question, using the BM25 formula.

    Rare words count more than common ones, and repeating a word helps less each time.
    """

    def __init__(self, chunks: list[Chunk]):
        self.counts = {chunk.id: Counter(words(chunk.text)) for chunk in chunks}
        self.average = sum(c.total() for c in self.counts.values()) / len(self.counts)
        self.found_in = Counter(word for c in self.counts.values() for word in c)

    def search(self, question: str) -> list[str]:
        scores = {chunk_id: self._score(question, chunk_id) for chunk_id in self.counts}
        ranked = sorted(scores, key=scores.get, reverse=True)
        return [chunk_id for chunk_id in ranked if scores[chunk_id] > 0]

    def _score(self, question, chunk_id):
        counts = self.counts[chunk_id]
        length = 0.25 + 0.75 * counts.total() / self.average
        total = 0.0
        for word in words(question):
            n = self.found_in[word]
            rarity = math.log(1 + (len(self.counts) - n + 0.5) / (n + 0.5))
            total += rarity * counts[word] * 2.5 / (counts[word] + 1.5 * length)
        return total


class VectorIndex:
    """Ranks chunks by how close their embeddings are to the question's embedding."""

    def __init__(self, collection, embed):
        self.collection = collection  # a Chroma collection
        self.embed = embed  # a function that turns a list of texts into embeddings

    def add(self, chunks: list[Chunk]):
        self.collection.add(
            ids=[chunk.id for chunk in chunks],
            documents=[chunk.text for chunk in chunks],
            embeddings=self.embed([chunk.text for chunk in chunks], "document"),
        )

    def search(self, question: str) -> list[str]:
        found = self.collection.query(
            query_embeddings=self.embed([question], "query"), n_results=self.collection.count()
        )
        return found["ids"][0]


def combine(*rankings: list[str]) -> list[str]:
    """Reciprocal rank fusion: a chunk scores points for being near the top of each list.

    It uses only the positions, because the two kinds of scores can't be compared.
    """
    points = Counter()
    for ranking in rankings:
        for position, chunk_id in enumerate(ranking, start=1):
            points[chunk_id] += 1 / (60 + position)
    return [chunk_id for chunk_id, _ in points.most_common()]
