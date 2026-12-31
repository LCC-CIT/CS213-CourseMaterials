"""Sends prompts to a chat completion API."""

from openai import OpenAI

from . import config


def make_client() -> OpenAI:
    if not config.API_KEY:
        raise ValueError("No OPENROUTER_API_KEY found in the .env file.")
    return OpenAI(base_url=config.BASE_URL, api_key=config.API_KEY)


def ask(client, system_prompt: str, user_prompt: str) -> str:
    """Send one request and return the text of the answer."""
    response = client.chat.completions.create(
        model=config.MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
    )
    return response.choices[0].message.content
