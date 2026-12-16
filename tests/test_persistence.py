"""The Phase 1 gate: a USO survives save -> load with zero loss or confusion."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pytest

from unse import USO, load, save
from unse.core.uso import ChannelType, Modality


def _rich_uso() -> USO:
    rng = np.random.default_rng(42)
    uso = USO.create(
        rng.standard_normal((500, 3)),
        channel_names=["Fz", "Cz", "Pz"],
        channel_types=[ChannelType.EEG, ChannelType.EEG, ChannelType.EOG],
        sampling_rate=256.0,
        modality=Modality.EEG,
        subject="S007",
        session="rest-01",
        source="synthetic.edf",
    )
    uso.provenance.append("ingest", path="synthetic.edf", channels=3)
    uso.provenance.append("bandpass", lo=0.5, hi=40.0, order=4)
    uso.provenance.append("re_reference", scheme="average")
    return uso


def test_round_trip_is_lossless(tmp_path: Path) -> None:
    original = _rich_uso()
    target = tmp_path / "recording.unse"
    save(original, target)
    recovered = load(target)

    np.testing.assert_array_equal(
        np.asarray(original.data.to_numpy()), np.asarray(recovered.data.to_numpy())
    )
    assert recovered.metadata == original.metadata
    assert recovered.provenance.to_jsonl() == original.provenance.to_jsonl()
    assert recovered.shape == original.shape
    assert recovered.channel_names == original.channel_names
    assert recovered.duration == pytest.approx(original.duration)


def test_layout_is_three_files(tmp_path: Path) -> None:
    target = tmp_path / "recording.unse"
    save(_rich_uso(), target)
    assert (target / "signal.zarr").is_dir()
    assert (target / "metadata.json").is_file()
    assert (target / "provenance.jsonl").is_file()


def test_channel_names_live_in_metadata_not_zarr(tmp_path: Path) -> None:
    import json

    target = tmp_path / "recording.unse"
    save(_rich_uso(), target)
    meta = json.loads((target / "metadata.json").read_text())
    assert meta["channel_names"] == ["Fz", "Cz", "Pz"]


def test_time_coord_recomputed_from_fs(tmp_path: Path) -> None:
    original = _rich_uso()
    target = tmp_path / "recording.unse"
    save(original, target)
    recovered = load(target)
    expected = np.arange(original.n_samples) / original.metadata.sampling_rate
    np.testing.assert_allclose(
        np.asarray(recovered.data.coords["time"]), expected  # type: ignore
    )


def test_load_missing_directory_raises(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError):
        load(tmp_path / "does-not-exist.unse")


def test_load_incomplete_directory_raises(tmp_path: Path) -> None:
    target = tmp_path / "broken.unse"
    target.mkdir()
    (target / "metadata.json").write_text("{}")
    with pytest.raises(FileNotFoundError):
        load(target)


def test_empty_provenance_round_trips(tmp_path: Path) -> None:
    uso = USO.create(np.zeros((10, 2)), ["a", "b"], ["eeg", "eeg"], 100.0, "eeg")
    target = tmp_path / "plain.unse"
    save(uso, target)
    recovered = load(target)
    assert len(recovered.provenance) == 0
    assert recovered.metadata == uso.metadata
