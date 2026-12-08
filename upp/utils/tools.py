from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover
    from pathlib import Path


def path_append(path: Path, suffix: str):
    return path.parent / f"{path.stem}_{suffix}{path.suffix}"


def common_fields(files: list[str | Path]) -> dict[str, list[str]]:
    """Return, per dataset, the fields present in all of the given h5 files.

    Field order follows the first file. Used to keep "all" variables in the test split
    when the inputs come from productions with slightly different sets of variables.
    """
    import h5py

    common: dict[str, list[str]] | None = None
    for fname in files:
        with h5py.File(fname, "r") as f:
            fields = {
                k: list(f[k].dtype.names)
                for k in f
                if isinstance(f[k], h5py.Dataset) and f[k].dtype.names
            }
        if common is None:
            common = fields
        else:
            common = {
                k: [v for v in common[k] if v in set(fields[k])] for k in common if k in fields
            }
    return common or {}
