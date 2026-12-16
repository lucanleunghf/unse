"""`.unse` persistence: save and load a Universal Signal Object with zero loss.

On-disk layout (a directory):
    signal.zarr      numeric array only (float64, dims time x channel)
    metadata.json    serialized USOMetadata (channel names live here, not in zarr)
    provenance.jsonl one ProvenanceEntry per line

Channel names are deliberately NOT a zarr coordinate (string dtypes are the
portability trap in zarr v3); the loader reattaches them from metadata. The
time coordinate is recomputed on load as arange(n)/fs — Phase 1 assumes
uniform sampling.
"""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING

import numpy as np
import xarray as xr
import zarr

from .provenance import ProvenanceGraph
from .uso import USO, USOMetadata

if TYPE_CHECKING:
    from os import PathLike

__all__ = ["load", "save"]

_SIGNAL = "signal.zarr"
_METADATA = "metadata.json"
_PROVENANCE = "provenance.jsonl"


def save(uso: USO, path: str | PathLike[str]) -> None:
    """Write a USO to a `.unse` directory at ``path`` (created if absent)."""
    directory = Path(path)
    directory.mkdir(parents=True, exist_ok=True)

    values = np.asarray(uso.data.to_numpy(), dtype=np.float64)  # type: ignore
    signal_path = directory / _SIGNAL
    array = zarr.open_array(  # type: ignore
        str(signal_path), mode="w", shape=values.shape, dtype="float64"
    )
    array[:] = values

    (directory / _METADATA).write_text(uso.metadata.model_dump_json(indent=2))
    (directory / _PROVENANCE).write_text(uso.provenance.to_jsonl())


def load(path: str | PathLike[str]) -> USO:
    """Read a `.unse` directory back into a USO, bitwise-identical to the source."""
    directory = Path(path)
    if not directory.is_dir():
        raise FileNotFoundError(f"no .unse directory at {directory}")

    signal_path = directory / _SIGNAL
    metadata_path = directory / _METADATA
    provenance_path = directory / _PROVENANCE
    for required in (signal_path, metadata_path, provenance_path):
        if not required.exists():
            raise FileNotFoundError(f"missing {required.name} in {directory}")

    array = zarr.open_array(str(signal_path), mode="r")  # type: ignore
    values = np.asarray(array[:], dtype=np.float64)  # type: ignore

    metadata = USOMetadata.model_validate_json(metadata_path.read_text())
    provenance = ProvenanceGraph.from_jsonl(provenance_path.read_text())

    time = np.arange(values.shape[0], dtype=np.float64) / metadata.sampling_rate
    data = xr.DataArray(
        values,
        dims=("time", "channel"),
        coords={"time": time, "channel": list(metadata.channel_names)},
    )
    return USO(data=data, metadata=metadata, provenance=provenance)
