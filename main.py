#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Prints exactly one status update an AI agent would give at the daily
standup: what it shipped, what it is working on, and what is blocking it.
"""

SHIPPED = "Shipped a fix for a bug I introduced, reviewed, and approved"
WORKING = "Today: 47 tests green"
BLOCKED = "Blocked: waiting on myself to review my own PR"

LINE = SHIPPED + " \u2014 all before lunch. " + WORKING + ". " + BLOCKED + "."


def main() -> None:
    print(LINE)


if __name__ == "__main__":
    main()
