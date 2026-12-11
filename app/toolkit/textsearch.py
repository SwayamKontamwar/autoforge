"""Utility functions for simple text searching.

Provides a fuzzy similarity ratio based on Levenshtein distance and a simple
highlight helper that wraps occurrences of a query in a string with markers.
"""

from __future__ import annotations

from typing import List, Optional


def _levenshtein(a: str, b: str) -> int:
    """Return the Levenshtein distance between *a* and *b*.

    This implementation uses a classic dynamic‑programming matrix with O(len(a) *
    len(b)) time and O(min(len(a), len(b))) space.
    """
    if a == b:
        return 0
    if not a:
        return len(b)
    if not b:
        return len(a)

    # Ensure the shorter string is *a* to minimise space.
    if len(a) > len(b):
        a, b = b, a

    previous_row: List[int] = list(range(len(a) + 1))
    for i, ch_b in enumerate(b, start=1):
        current_row: List[int] = [i]
        for j, ch_a in enumerate(a, start=1):
            insertions = previous_row[j] + 1
            deletions = current_row[j - 1] + 1
            substitutions = previous_row[j - 1] + (ch_a != ch_b)
            current_row.append(min(insertions, deletions, substitutions))
        previous_row = current_row
    return previous_row[-1]


def fuzzy_ratio(a: str, b: str) -> int:
    """Return a similarity percentage between *a* and *b*.

    The percentage is based on the Levenshtein distance and the length of the
    longer string.  Results are rounded down to the nearest integer.
    """
    if not a and not b:
        return 100
    if not a or not b:
        return 0
    distance = _levenshtein(a, b)
    max_len = max(len(a), len(b))
    return int((max_len - distance) * 100 / max_len)


def fuzzy_best_match(query: str, candidates: List[str]) -> Optional[str]:
    """Return the candidate with the highest fuzzy similarity to *query*.

    If *candidates* is empty, ``None`` is returned.  Ties are resolved by the
    order of *candidates* (first highest wins).
    """
    if not candidates:
        return None
    best: Optional[str] = None
    best_score = -1
    for cand in candidates:
        score = fuzzy_ratio(query, cand)
        if score > best_score:
            best_score = score
            best = cand
    return best


def ngrams(s: str, n: int) -> List[str]:
    """Return a list of *n*-gram substrings of *s*.

    If *n* is larger than the length of *s* or non‑positive, an empty list is
    returned.
    """
    if n <= 0 or len(s) < n:
        return []
    return [s[i : i + n] for i in range(len(s) - n + 1)]


def highlight(text: str, query: str, marker: str = "**") -> str:
    """Wrap each occurrence of *query* in *text* with *marker*.

    The function performs a simple literal replacement; it is case‑sensitive
    and does not handle overlapping matches.  If *query* is empty, *text* is
    returned unchanged.
    """
    if not query:
        return text
    return text.replace(query, f"{marker}{query}{marker}")
