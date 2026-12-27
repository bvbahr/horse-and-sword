"""zip-folder.py FOLDER ZIP: writes FOLDER, under its own name, to ZIP.

The same files give the same bytes: entries go in the order of their names, and each carries one fixed time and only
whether it can be run, not who built it or when.
"""

import os
import sys
import zipfile
from pathlib import Path

folder = Path(sys.argv[1])
target = sys.argv[2]

with zipfile.ZipFile(target, "w") as archive:
    for path in sorted(p for p in folder.rglob("*") if p.is_file()):
        entry = zipfile.ZipInfo(path.relative_to(folder.parent).as_posix(), date_time=(1980, 1, 1, 0, 0, 0))
        entry.create_system = 3  # Unix, whose permissions unzip restores
        entry.external_attr = (0o100755 if os.access(path, os.X_OK) else 0o100644) << 16
        archive.writestr(entry, path.read_bytes(), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
