from app.toolkit.textsearch import highlight


def test_highlight_basic() -> None:
    assert highlight("hello world", "world") == "hello **world**"


def test_highlight_multiple_and_empty_query() -> None:
    # Multiple occurrences should all be highlighted
    assert highlight("ababab", "ab") == "**ab****ab****ab**"
    # Empty query returns the original text unchanged
    assert highlight("nothing changes", "") == "nothing changes"
