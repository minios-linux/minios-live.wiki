#!/usr/bin/env python3
"""Compatibility wrapper for the wiki synchronization workflow.

The GitHub Wiki is generated from ../docs by sync-from-docs.sh. Keep this
entrypoint so older local commands still run the full synchronization instead
of regenerating an English-only sidebar.
"""

import subprocess
from pathlib import Path


if __name__ == "__main__":
    script = Path(__file__).resolve().with_name("sync_from_docs.py")
    subprocess.run(["python3", str(script)], check=True)
