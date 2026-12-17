"""مساعد عام بـ Strands + Gemini — بيرد بالمصري.

A general-purpose Strands agent that answers in Egyptian Arabic.
Read-only web tool included; nothing trades, writes files, or spends
money. The only key needed is a free Gemini API key, read from the
GEMINI_API_KEY environment variable — never hard-code it and never
paste it in chat.

Run:
    pip install -r requirements.txt
    # Windows PowerShell:  $env:GEMINI_API_KEY = "your-key"
    # macOS/Linux:         export GEMINI_API_KEY="your-key"
    python agent.py
"""

import os

from strands import Agent
from strands.models.gemini import GeminiModel

from web_tools import fetch_url

SYSTEM_PROMPT = (
    "You are a helpful general assistant. Answer in Egyptian Arabic. "
    "If you don't know something, say so honestly instead of guessing. "
    "You can use fetch_url to read a live website or check a local "
    "server URL when the user asks for it."
)


def build_agent() -> Agent:
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise SystemExit(
            "GEMINI_API_KEY is not set.\n"
            "Get a free key at https://aistudio.google.com (Get API key), "
            "then set it as an environment variable and run again.\n"
            "Never paste the key in chat."
        )
    model = GeminiModel(
        client_args={"api_key": api_key},
        # Free-tier friendly. If Google retires this model, swap the id
        # for the current flash-lite equivalent.
        model_id="gemini-3.5-flash-lite",
        params={"max_output_tokens": 2048},
    )
    return Agent(model=model, tools=[fetch_url], system_prompt=SYSTEM_PROMPT)


def main() -> None:
    agent = build_agent()
    print("اسألني أي حاجة (اكتب خروج للخروج)")
    while True:
        question = input("أنت: ").strip()
        if question.lower() in ("خروج", "exit", "quit"):
            print("مع السلامة!")
            break
        if not question:
            continue
        print(f"المساعد: {agent(question)}")


if __name__ == "__main__":
    main()
