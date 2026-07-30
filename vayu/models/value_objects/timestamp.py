"""
Timestamp value object.

Provides a single, timezone-aware representation of time
throughout the Vayu platform.
"""

from __future__ import annotations
from datetime import UTC, datetime
from dataclasses import dataclass, field

@dataclass(frozen=True, slots=True)
class Timestamp:
  """Immutable UTC timestamp"""
  value: datetime = field(default_factory=lambda: datetime.now(UTC))

  def isoformat(self) -> str:
    """Return ISO 8601 representation."""
    return self.value.isoformat()
