"""Line tokenization and variable normalization."""

from __future__ import annotations

import re
from typing import List

_PATTERNS = [
    re.compile(r"^\d{1,3}(?:\.\d{1,3}){3}$"),                    # IPv4
    re.compile(r"^[0-9a-fA-F]{8}-(?:[0-9a-fA-F]{4}-){3}[0-9a-fA-F]{12}$"),  # UUID
    re.compile(r"^[0-9a-fA-F]{16,}$"),                           # long hex
    re.compile(r"^\d+(?:\.\d+)?$"),                              # numbers
    re.compile(r"^\d{4}-\d{2}-\d{2}([T ]\d{2}:\d{2}(:\d{2})?)?"),  # dates
]

WILDCARD = "<*>"


def normalize_token(token: str) -> str:
    """Map obvious variable tokens to the wildcard."""
    stripped = token.strip("\"'")
    if any(p.match(stripped) for p in _PATTERNS):
        return WILDCARD
    return token


def tokenize_line(line: str) -> List[str]:
    """Whitespace-split, punctuation-trimmed, normalized tokens."""
    raw = line.strip().split()
    return [normalize_token(tok) for tok in raw if tok]
