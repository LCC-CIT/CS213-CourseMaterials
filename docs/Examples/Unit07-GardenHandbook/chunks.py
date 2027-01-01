"""Splits Markdown files into chunks, one for each section."""

import re
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Chunk:
    id: str
    file: str
    heading: str
    text: str


def split_words(text: str, max_words: int) -> list[str]:
    """Split text that's too long at the end of a sentence."""
    parts, current = [], []
    for sentence in re.split(r"(?<=[.!?])\s+", text.strip()):
        if current and len(" ".join([*current, sentence]).split()) > max_words:
            parts.append(" ".join(current))
            current = []
        current.append(sentence)
    return [*parts, " ".join(current)] if current else parts


def split_file(name: str, text: str, max_words: int) -> list[Chunk]:
    chunks = []
    title = ""
    for section in re.split(r"^(?=#{1,2} )", text, flags=re.MULTILINE):
        first, _, body = section.strip().partition("\n")
        heading = first.lstrip("# ")
        if first.startswith("# "):
            title = heading
        if not body.strip():
            continue
        for number, part in enumerate(split_words(body, max_words)):
            # Put the headings in the text. They often have the words people search for.
            chunk_text = f"{title}: {heading}\n{part}"
            chunks.append(Chunk(f"{name}#{heading}#{number}", name, heading, chunk_text))
    return chunks


def load_folder(folder: Path, max_words: int) -> list[Chunk]:
    chunks = []
    for path in sorted(folder.glob("*.md")):
        chunks += split_file(path.name, path.read_text(encoding="utf-8"), max_words)
    return chunks
