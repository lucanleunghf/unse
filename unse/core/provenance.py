"""Append-only provenance graph: every operation applied to a signal, recorded."""

from __future__ import annotations

from collections.abc import Iterator
from datetime import UTC, datetime
from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class ProvenanceEntry(BaseModel):
    """One immutable record of an operation applied to a signal.

    Attributes:
        op: The operation name (e.g. "bandpass", "re_reference", "ingest_edf").
        params: The operation's parameters, JSON-serializable.
        ts: UTC timestamp of when the entry was recorded.
    """

    model_config = ConfigDict(frozen=True)

    op: str
    params: dict[str, Any] = Field(default_factory=dict)
    ts: datetime = Field(default_factory=lambda: datetime.now(UTC))


class ProvenanceGraph:
    """Append-only log of every operation applied to a signal.

    The graph is the "receipt" the Universal Signal Object carries: any
    question of the form "what exactly was done to this signal?" is answered
    by reading it in order.
    """

    def __init__(self, entries: list[ProvenanceEntry] | None = None) -> None:
        self._entries: list[ProvenanceEntry] = list(entries or [])

    def append(self, op: str, **params: Any) -> ProvenanceEntry:
        """Record one operation and return the immutable entry."""
        entry = ProvenanceEntry(op=op, params=params)
        self._entries.append(entry)
        return entry

    @property
    def entries(self) -> tuple[ProvenanceEntry, ...]:
        """Immutable view of all entries, in order."""
        return tuple(self._entries)

    @property
    def last(self) -> ProvenanceEntry | None:
        """The most recent entry, or None if the graph is empty."""
        return self._entries[-1] if self._entries else None

    def __len__(self) -> int:
        return len(self._entries)

    def __iter__(self) -> Iterator[ProvenanceEntry]:
        return iter(self._entries)

    def __repr__(self) -> str:  # pragma: no cover
        return f"ProvenanceGraph({len(self._entries)} entries)"

    def to_jsonl(self) -> str:
        """Serialize to newline-delimited JSON, one entry per line."""
        return "\n".join(entry.model_dump_json() for entry in self._entries)

    @classmethod
    def from_jsonl(cls, text: str) -> ProvenanceGraph:
        """Rebuild from newline-delimited JSON. Round-trips exactly."""
        entries = [
            ProvenanceEntry.model_validate_json(line)
            for line in text.splitlines()
            if line.strip()
        ]
        return cls(entries)
