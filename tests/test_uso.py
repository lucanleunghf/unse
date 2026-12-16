"""Tests for the Universal Signal Object: construction, validation, accessors."""

from __future__ import annotations

from typing import Any, cast

import numpy as np
import pytest
import xarray as xr

from unse.core.provenance import ProvenanceGraph
from unse.core.uso import USO, ChannelType, Modality, USOMetadata


def _make_metadata(n_channels: int = 4, fs: float = 250.0) -> USOMetadata:
    return USOMetadata(
        modality=Modality.EEG,
        channel_names=[f"ch{i}" for i in range(n_channels)],
        channel_types=[ChannelType.EEG] * n_channels,
        sampling_rate=fs,
    )


def test_create_builds_time_coordinates_from_fs() -> None:
    rng = np.random.default_rng(0)
    arr = rng.standard_normal((1000, 4))
    uso = USO.create(
        arr,
        channel_names=["ch0", "ch1", "ch2", "ch3"],
        channel_types=["eeg"] * 4,
        sampling_rate=250.0,
        modality="eeg",
        subject="S001",
    )

    assert uso.shape == (1000, 4)
    assert uso.n_channels == 4
    assert uso.n_samples == 1000
    assert uso.duration == pytest.approx(4.0)
    assert uso.channel_names == ["ch0", "ch1", "ch2", "ch3"]
    assert uso.metadata.subject == "S001"
    expected_time = np.arange(1000) / 250.0
    time_coords: Any = uso.data.coords
    time_coord = cast("Any", time_coords["time"])
    np.testing.assert_allclose(np.asarray(time_coord), expected_time)


def test_provenance_is_auto_created_and_appendable() -> None:
    uso = USO.create(np.zeros((10, 2)), ["a", "b"], ["eeg", "eeg"], 100.0, "eeg")
    assert isinstance(uso.provenance, ProvenanceGraph)
    assert len(uso.provenance) == 0
    uso.provenance.append("ingest", path="test.edf")
    assert len(uso.provenance) == 1
    assert uso.provenance.last is not None
    assert uso.provenance.last.op == "ingest"


def test_rejects_wrong_dims() -> None:
    arr = np.zeros((4, 100))
    da = xr.DataArray(arr, dims=("channel", "time"))  # reversed order
    with pytest.raises(ValueError, match="dims"):
        USO(da, _make_metadata(4))


def test_rejects_channel_count_mismatch() -> None:
    da = xr.DataArray(np.zeros((100, 8)), dims=("time", "channel"))
    with pytest.raises(ValueError, match="channels"):
        USO(da, _make_metadata(4))


def test_create_rejects_wrong_2d_shape() -> None:
    with pytest.raises(ValueError, match="2D"):
        USO.create(np.zeros((100,)), ["a"], ["eeg"], 100.0, "eeg")


@pytest.mark.parametrize("bad_fs", [0.0, -1.0, float("nan"), float("inf")])
def test_rejects_invalid_sampling_rate(bad_fs: float) -> None:
    with pytest.raises(ValueError, match="sampling_rate"):
        USOMetadata(
            modality=Modality.EEG,
            channel_names=["a"],
            channel_types=[ChannelType.EEG],
            sampling_rate=bad_fs,
        )


def test_rejects_name_type_length_mismatch() -> None:
    with pytest.raises(ValueError, match="length"):
        USOMetadata(
            modality=Modality.EEG,
            channel_names=["a", "b"],
            channel_types=[ChannelType.EEG],
            sampling_rate=100.0,
        )


def test_rejects_zero_channels() -> None:
    with pytest.raises(ValueError, match="channel"):
        USOMetadata(
            modality=Modality.EEG,
            channel_names=[],
            channel_types=[],
            sampling_rate=100.0,
        )
