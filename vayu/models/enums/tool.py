"""
Tool-related enumerations.
"""

from __future__ import annotations

from enum import StrEnum


class ToolCategory(StrEnum):
    """High-level tool categories."""

    COMMUNICATION = "communication"
    PRODUCTIVITY = "productivity"
    DEVELOPMENT = "development"
    DATA = "data"
    FILESYSTEM = "filesystem"
    WEB = "web"
    SYSTEM = "system"


class ToolPermission(StrEnum):
    """Permission level required by a tool."""

    READ = "read"
    WRITE = "write"
    ADMIN = "admin"
