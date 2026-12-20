from __future__ import annotations

import os
from pathlib import Path

from hatchling.builders.hooks.plugin.interface import BuildHookInterface


class DataFilesHook(BuildHookInterface):
    def initialize(self, version, build_data):
        data_dir = Path(self.root, "src/skhep_testdata/data")
        data_files = sorted(
            path.name
            for path in data_dir.iterdir()
            if path.suffix in {".root", ".lhe", ".gz", ".json", ".hdf5"}
            and path.is_file()
        )
        # A slim sdist already carries the index but has no data to regenerate it from.
        if data_files:
            (data_dir / "file_list.txt").write_text(
                "".join(f"{name}\n" for name in data_files), encoding="utf-8"
            )
        if version != "editable" and os.environ.get("SKHEP_DATA"):
            build_data["artifacts"].extend(
                f"/src/skhep_testdata/data/{name}" for name in data_files
            )
