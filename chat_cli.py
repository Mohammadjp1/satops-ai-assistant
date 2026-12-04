#!/usr/bin/env python3
"""SatOps AI Assistant -- terminal chat.

Uses the same offline retrieval engine as the web UI.

Run:
    python3 chat_cli.py

Commands inside the chat:
    /topics   list topics the assistant can answer
    /reset    clear the follow-up context
    /quit     exit (also: exit, quit, Ctrl+C, Ctrl+D)
"""

from engine import ChatSession, suggested_topics

BANNER = """\
============================================================
  SatOps AI Assistant -- offline satellite-operations Q&A
  Ask about link budgets, rain fade, ACM, tracking, NOC work
  and more. Commands: /topics  /reset  /quit
============================================================"""


def main():
    print(BANNER)
    session = ChatSession()
    while True:
        try:
            question = input("\nYou: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye.")
            break

        if not question:
            continue

        lowered = question.lower()
        if lowered in ("/quit", "quit", "exit"):
            print("Goodbye.")
            break
        if lowered == "/topics":
            print("SatOps: I can answer questions about:")
            for topic in suggested_topics(limit=50):
                print("  - " + topic)
            continue
        if lowered == "/reset":
            session.reset()
            print("SatOps: Context cleared.")
            continue

        result = session.ask(question)
        label = result["topic"] if result["topic"] else "no confident match"
        print("\nSatOps [{}]: {}".format(label, result["answer"]))


if __name__ == "__main__":
    main()
