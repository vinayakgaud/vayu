"""
Metadata value object.
"""

from __future__ import annotations
from dataclasses import dataclass, field
from typing import TypeAlias

MetadataValue: TypeAlias = (
  str
  | int
  | float
  | bool
  | list["MetadataValue"]
  | dict[str, "MetadataValue"]
  | None
)

@dataclass(slots=True)
class Metadata:
  """Extensible metadata attached to domain objects."""

  values: dict[str, MetadataValue] = field(default_factory=dict)

  def get(self, key: str, default: MetadataValue = None) -> MetadataValue:
    return self.values.get(key, default)

  def add(self, key: str, value: MetadataValue) -> None:
    self.values[key] = value

  def update(self, values: dict[str, MetadataValue]) -> None:
    self.values.update(values)

  def __contains__(self, key: str) -> bool:
    return key in self.values

  def __getitem__(self, key: str) -> MetadataValue:
    return self.values[key]
