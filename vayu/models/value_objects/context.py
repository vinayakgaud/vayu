"""
Execution context.
"""

from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any

@dataclass(slots=True)
class Context:
  """Execution context shared across a task lifecycle."""
  values: dict[str, Any] = field(default_factory=dict)
