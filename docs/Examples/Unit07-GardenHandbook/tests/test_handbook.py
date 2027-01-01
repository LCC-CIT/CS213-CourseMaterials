import json
from pathlib import Path

import chromadb

import app
from chunks import Chunk, load_folder, split_file, split_words
from search import KeywordIndex, VectorIndex, combine

FOLDER = Path(__file__).parent.parent


def chunk(name, text):
    return Chunk(name, "f.md", name, text)


def test_each_section_is_a_chunk_with_its_headings():
    chunks = split_file("water.md", "# Water\n\n## Hoses\n\nCoil them.\n\n## Hours\n\nEarly.", 50)
    assert [c.heading for c in chunks] == ["Hoses", "Hours"]
    assert chunks[0].text == "Water: Hoses\nCoil them."


def test_long_sections_are_split_between_sentences():
    assert split_words("One two three. Four five. Six.", max_words=5) == [
        "One two three. Four five.",
        "Six.",
    ]


def test_every_expected_source_is_in_the_handbook():
    headings = {c.heading for c in load_folder(FOLDER / "docs", 120)}
    questions = json.loads((FOLDER / "questions.json").read_text(encoding="utf-8"))
    assert {q["source"] for q in questions if q["source"]} <= headings


def test_keyword_search_finds_an_exact_code():
    index = KeywordIndex([chunk("a", "Fill in form G-2."), chunk("b", "Fill in the hole.")])
    assert index.search("Where is G-2?") == ["a"]


def test_vector_search_returns_the_closest_first():
    vectors = {"cats": [1.0, 0.0], "cars": [0.0, 1.0], "kittens": [0.9, 0.1]}
    database = chromadb.EphemeralClient()
    collection = database.get_or_create_collection("test", embedding_function=None)
    index = VectorIndex(collection, lambda texts, kind: [vectors[text] for text in texts])
    index.add([chunk("cars", "cars"), chunk("cats", "cats")])
    assert index.search("kittens") == ["cats", "cars"]


def test_combine_rewards_chunks_that_both_searches_found():
    assert combine(["a", "b", "c"], ["d", "b"])[0] == "b"


def test_cited_ignores_sources_that_do_not_exist():
    sources = [chunk("a", "A"), chunk("b", "B")]
    assert app.cited("Yes [2], and also [7].", sources) == [sources[1]]


def test_the_prompt_has_every_source():
    messages = app.make_messages("Why?", [chunk("a", "First"), chunk("b", "Second")])
    assert "[1] First" in messages[1]["content"] and "[2] Second" in messages[1]["content"]
