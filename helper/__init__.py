"""Pepper Helper v1 — volunteer compute client for Pepper

Your PC donates idle GPU/CPU to Pepper's batch media-render queue.
Your machine never sees Pepper's memory, conversations, tools, or files —
only render prompts and coarse resource stats.
"""

from helper.protocol import PROTOCOL_V

__all__ = ["PROTOCOL_V"]
