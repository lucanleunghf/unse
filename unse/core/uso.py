"""The Universal Signal Object: one common representation for any neural signal."""

from __future__ import annotations

from datetime import datetime
from enum import StrEnum
from typing import TYPE_CHECKING

import numpy as np
import xarray as xr
from pydantic import BaseModel, field_validator, model_validator

from .provenance import ProvenanceGraph

if TYPE_CHECKING:
    from collections.abc import Sequence

__all__ = ["USO", "ChannelType", "Modality", "USOMetadata"]


class Modality(StrEnum):
    """The recording modality a signal belongs to."""

    EEG = "eeg"
    MEG = "meg"
    IEEG = "ieeg"
    FMRI = "fmri"
    FNIRS = "fnirs"
    ECG = "ecg"
    EMG = "emg"
    EOG = "eog"
    EDA = "eda"
    UNKNOWN = "unknown"


class ChannelType(StrEnum):
    """Per-channel label, aligned with (but finer than) the modality."""

    EEG = "eeg"
    EOG = "eog"
    ECG = "ecg"
    EMG = "emg"
    EDA = "eda"
    MEG = "meg"
    IEEG = "ieeg"
    FNIRS = "fnirs"
    FMRI = "fmri"
    MISC = "misc"


class USOMetadata(BaseModel):
    """Structured metadata carried alongside the signal."""

    modality: Modality
    channel_names: list[str]
    channel_types: list[ChannelType]
    sampling_rate: float
    recording_start: datetime | None = None
    subject: str | None = None
    session: str | None = None
    source: str | None = None

    @field_validator("sampling_rate")
    @classmethod
    def _positive_finite_fs(cls, v: float) -> float:
        if not np.isfinite(v) or v <= 0:
            raise ValueError("sampling_rate must be a positive, finite number")
        return v

    @model_validator(mode="after")
    def _channels_consistent(self) -> USOMetadata:
        if len(self.channel_names) != len(self.channel_types):
            raise ValueError(
                f"channel_names ({len(self.channel_names)}) and channel_types "
                f"({len(self.channel_types)}) must have the same length"
            )
        if not self.channel_names:
            raise ValueError("a signal must have at least one channel")
        return self


class USO:
    """A neural signal in the universal representation.

    The signal itself is an xarray DataArray with dimensions
    (``time``, ``channel``) — time in seconds, channels named by metadata.
    The object owns its metadata and an append-only provenance graph
    recording every operation applied to it.
    """

    def __init__(
        self,
        data: xr.DataArray,
        metadata: USOMetadata,
        provenance: ProvenanceGraph | None = None,
    ) -> None:
        if data.dims != ("time", "channel"):
            raise ValueError(
                f"data must have dims ('time', 'channel'), got {tuple(data.dims)}"
            )
        n_channels = int(data.sizes["channel"])
        if n_channels != len(metadata.channel_names):
            raise ValueError(
                f"data has {n_channels} channels but metadata lists "
                f"{len(metadata.channel_names)} channel names"
            )
        self._data = data  # create() and persistence provide float64
        self._metadata = metadata
        self._provenance = provenance if provenance is not None else ProvenanceGraph()

    @classmethod
    def create(
        cls,
        data: np.ndarray,
        channel_names: Sequence[str],
        channel_types: Sequence[ChannelType | str],
        sampling_rate: float,
        modality: Modality | str,
        **metadata: object,
    ) -> USO:
        """Convenience constructor: array in, time coordinates built from fs."""
        metadata_model = USOMetadata(
            modality=Modality(modality),
            channel_names=list(channel_names),
            channel_types=[ChannelType(c) for c in channel_types],
            sampling_rate=float(sampling_rate),
            **metadata,  # type: ignore[arg-type]
        )
        arr = np.asarray(data, dtype=np.float64)
        if arr.ndim != 2 or arr.shape[1] != len(metadata_model.channel_names):
            raise ValueError(
                f"data must be 2D (time, channel) with {len(metadata_model.channel_names)} "
                f"columns, got shape {arr.shape}"
            )
        time = np.arange(arr.shape[0], dtype=np.float64) / metadata_model.sampling_rate
        da = xr.DataArray(
            arr,
            dims=("time", "channel"),
            coords={"time": time, "channel": list(metadata_model.channel_names)},
        )
        return cls(data=da, metadata=metadata_model)

    @property
    def data(self) -> xr.DataArray:
        return self._data

    @property
    def metadata(self) -> USOMetadata:
        return self._metadata

    @property
    def provenance(self) -> ProvenanceGraph:
        return self._provenance

    @property
    def shape(self) -> tuple[int, int]:
        return (int(self._data.sizes["time"]), int(self._data.sizes["channel"]))

    @property
    def n_samples(self) -> int:
        return int(self._data.sizes["time"])

    @property
    def n_channels(self) -> int:
        return int(self._data.sizes["channel"])

    @property
    def duration(self) -> float:
        return self.n_samples / self._metadata.sampling_rate

    @property
    def channel_names(self) -> list[str]:
        return list(self._metadata.channel_names)

    def __repr__(self) -> str:  # pragma: no cover
        return (
            f"USO(modality={self._metadata.modality.value}, "
            f"channels={self.n_channels}, samples={self.n_samples}, "
            f"fs={self._metadata.sampling_rate}, "
            f"provenance={len(self._provenance)})"
        )
