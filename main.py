#!/usr/bin/env python3
"""Delete 'biweekly' from the dictionary — make.fun one-word entry.

The word means both twice a week and every two weeks, so nobody has
ever known when the meeting actually is. Erasing it ends the argument.
"""

import hashlib
import os
import sys
from pathlib import Path

ENTRY = "biweekly"
EXPECTED_SHA256 = "bd4fb5c3c86ddbc60929a849814c3442bad74bb57ee9880ddc6f52569ae41df3"


def fingerprint(text: str) -> str:
    """Return the SHA-256 hex digest of the entry text."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def output_dir() -> Path:
    """Resolve the output directory from the environment, default /output."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(raw)


def deliver() -> int:
    """Write the entry to entry.txt and verify size and hash."""
    target = output_dir() / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = ENTRY.encode("utf-8")
    target.write_bytes(payload)
    written = target.read_bytes()
    if written != payload:
        print("mismatch: written bytes differ from entry", file=sys.stderr)
        return 1
    if fingerprint(written.decode("utf-8")) != EXPECTED_SHA256:
        print("mismatch: sha256 does not match expected", file=sys.stderr)
        return 1
    print(f"wrote {target} ({len(written)} bytes, sha256 {EXPECTED_SHA256[:12]}...)")
    return 0


if __name__ == "__main__":
    raise SystemExit(deliver())
