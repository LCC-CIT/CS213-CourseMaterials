"""Make practice posts for a class forum. They have no labels; labeling is the teacher's job."""

import json
import random
from pathlib import Path

DATA = Path(__file__).parent / "data"

TOPICS = [
    "the week 3 quiz", "lab 4", "the term project", "the reading", "the code review form",
    "the midterm", "lab 2", "the starter code", "the discussion board", "the lecture video",
]  # fmt: skip
FRAMES = [
    "Could I get an extension on {topic}? I've been sick all week.",
    "The link to {topic} is broken. I get a 404 page.",
    "I think my score on {topic} is wrong. I lost points for something I turned in.",
    "When is {topic} due? Canvas and the syllabus have different dates.",
    "I can't open {topic}. It says that I don't have permission.",
    "Is {topic} required for the online section too?",
    "I submitted the wrong file for {topic}. Can you reopen it?",
    "Professor, can we meet to talk about {topic}? I'm really lost.",
    "My lab partner dropped the class. Who should I work with on {topic}?",
    "How many points is {topic} worth? I don't see it anywhere.",
    "There's a typo in {topic}, and it makes question 2 impossible.",
    "I have an accommodation letter. What do I need to do before {topic}?",
    "Canvas ate my work on {topic} and I don't know who to tell.",
    "Still waiting to hear back about my grade for {topic}.",
    "I just finished {topic}! That was fun.",
    "Thanks for the help with {topic}, everyone. It works now.",
    "Never mind my question about {topic}. I figured it out.",
    "Tip for {topic}: restart the server before you run the tests.",
    "I made flash cards for {topic} if anyone wants a copy.",
    "Anyone want to study for {topic} at the library on Saturday?",
    "Wow, {topic} was harder than I expected.",
    "Here's a video that helped me understand {topic}.",
    "Looking forward to {topic}!",
    "I liked how {topic} connects to what we did last term.",
    "Our group is done with {topic}. See you all on Tuesday.",
    "I agree with Maria about {topic}. Good point!",
    "Good luck on {topic}, everybody!",
    "Update on {topic}: reinstalling fixed it, so I'm all set.",
]


def main():
    posts = [frame.format(topic=topic) for frame in FRAMES for topic in TOPICS]
    random.Random(0).shuffle(posts)
    DATA.mkdir(exist_ok=True)
    with open(DATA / "posts.jsonl", "w", encoding="utf-8", newline="\n") as file:
        for post in posts[:200]:
            file.write(json.dumps({"post": post}) + "\n")
    print("Saved 200 posts.")


if __name__ == "__main__":
    main()
