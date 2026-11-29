"""Log template mining.

Groups similar log lines into templates by generalizing the token
positions where they differ (Drain-style, simplified). Numbers, IPs,
UUIDs, hex strings, and quoted payloads are normalized to wildcards
first, so "user 42 logged in" and "user 97 logged in" collapse to one
template with a count - the shape logs take before alerting on them.
"""

from .tokenize import normalize_token, tokenize_line
from .miner import Template, mine_templates

__all__ = ["Template", "mine_templates", "normalize_token", "tokenize_line"]

__version__ = "0.1.0"
