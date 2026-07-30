"""
Memory-related enumerations.
"""

from __future__ import annotations

from enum import StrEnum


class MemoryType(StrEnum):
    """Supported memory categories."""

    WORKING = "working"
    CONVERSATION = "conversation"
    EPISODIC = "episodic"
    SEMANTIC = "semantic"
    LONG_TERM = "long_term"
