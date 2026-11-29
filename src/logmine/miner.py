"""Template extraction by length-grouped generalization."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, List, Tuple

from .tokenize import WILDCARD, tokenize_line


@dataclass
class Template:
    tokens: List[str]
    count: int = 0
    examples: List[str] = field(default_factory=list)

    @property
    def pattern(self) -> str:
        return " ".join(self.tokens)

    def specificity(self) -> float:
        """Fraction of fixed (non-wildcard) positions."""
        if not self.tokens:
            return 0.0
        fixed = sum(1 for t in self.tokens if t != WILDCARD)
        return fixed / len(self.tokens)


def _generalize(a: List[str], b: List[str]) -> List[str]:
    return [x if x == y else WILDCARD for x, y in zip(a, b)]


def mine_templates(lines, max_examples: int = 2) -> List[Template]:
    """Cluster lines into templates.

    Two passes: group by (length, first token) - a cheap structural
    signature - then merge each line into its group's template by
    position-wise generalization. Groups whose template becomes mostly
    wildcards stay separate only while they share that signature.
    Returns templates sorted by count descending.
    """
    groups: Dict[Tuple[int, str], Template] = {}
    for line in lines:
        tokens = tokenize_line(line)
        if not tokens:
            continue
        key = (len(tokens), tokens[0])
        template = groups.get(key)
        if template is None:
            template = groups[key] = Template(tokens=list(tokens))
        else:
            template.tokens = _generalize(template.tokens, tokens)
        template.count += 1
        if len(template.examples) < max_examples:
            template.examples.append(line.strip())
    return sorted(groups.values(), key=lambda t: (-t.count, t.pattern))
