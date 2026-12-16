"""Tests for the provenance graph: append, serialize, rebuild, immutability."""

from __future__ import annotations

import pytest
from pydantic import ValidationError

from unse.core.provenance import ProvenanceEntry, ProvenanceGraph


def test_append_records_in_order() -> None:
    graph = ProvenanceGraph()
    graph.append("ingest", path="a.edf")
    graph.append("bandpass", lo=0.1, hi=75.0, order=4)
    graph.append("re_reference", scheme="average")

    assert len(graph) == 3
    assert [e.op for e in graph] == ["ingest", "bandpass", "re_reference"]
    assert graph.last is not None
    assert graph.last.op == "re_reference"
    assert graph.entries[1].params == {"lo": 0.1, "hi": 75.0, "order": 4}


def test_jsonl_round_trip_is_exact() -> None:
    graph = ProvenanceGraph()
    graph.append("ingest", path="a.edf", channels=8)
    graph.append("bandpass", lo=0.5, hi=40.0, labels=["x", "y"])
    text = graph.to_jsonl()

    rebuilt = ProvenanceGraph.from_jsonl(text)

    assert len(rebuilt) == 2
    for original, recovered in zip(graph.entries, rebuilt.entries, strict=True):
        assert recovered.op == original.op
        assert recovered.params == original.params
        assert recovered.ts == original.ts


def test_empty_graph_round_trip() -> None:
    graph = ProvenanceGraph()
    assert graph.to_jsonl() == ""
    assert len(ProvenanceGraph.from_jsonl("")) == 0
    assert graph.last is None


def test_entry_is_frozen() -> None:
    entry = ProvenanceEntry(op="ingest", params={"path": "a.edf"})
    with pytest.raises(ValidationError):
        entry.op = "changed"  # type: ignore[misc]


def test_construction_with_existing_entries() -> None:
    entries = [ProvenanceEntry(op="a"), ProvenanceEntry(op="b")]
    graph = ProvenanceGraph(entries)
    assert len(graph) == 2
    entries.append(ProvenanceEntry(op="c"))  # mutating the source list
    assert len(graph) == 2  # must not affect the graph
