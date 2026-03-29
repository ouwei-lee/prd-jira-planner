#!/usr/bin/env python3

import json
import os
from pathlib import Path


def main() -> int:
    cwd = Path.cwd()
    package_json = cwd / "package.json"

    if package_json.exists():
        try:
            data = json.loads(package_json.read_text(encoding="utf-8"))
        except Exception:
            data = {}
        name = data.get("name")
        if isinstance(name, str) and name.strip():
            print(name.strip())
            return 0

    print(cwd.name)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
