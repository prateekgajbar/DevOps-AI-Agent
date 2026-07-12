from services.ollama_client import ask_ollama


def select_tool(user_message: str):

    prompt = f"""
You are a DevOps Tool Selector.

Your job is to decide which tool should execute the user's request.

Available Tools:

1. linux
Commands:
- df -h
- pwd
- ls
- free -h
- lscpu
- hostname
- uptime

2. git
Commands:
- git status
- git branch
- git log --oneline -5

Rules:
- Return ONLY valid JSON.
- Do NOT explain.
- Do NOT add markdown.
- Format:

{{
    "tool": "linux",
    "command": "df -h"
}}

User Request:
{user_message}
"""

    response = ask_ollama(prompt)

    return response