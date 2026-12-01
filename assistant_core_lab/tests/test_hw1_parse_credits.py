"""Homework H1: edge-case tests for parse_credits."""

import pytest

from assistant_core.errors import InvalidRequest
from assistant_core.tools import parse_credits


@pytest.mark.parametrize("text", ["", "   "])
def test_parse_credits_empty_input(text: str) -> None:
    """Empty or whitespace-only input should raise InvalidRequest."""
    with pytest.raises(InvalidRequest):
        parse_credits(text)


def test_parse_credits_zero() -> None:
    """Zero credits and zero retake should be parsed as (0, 0)."""
    assert parse_credits("tuition for 0 credits") == (0, 0)
    assert parse_credits("0 credits and 0 retake") == (0, 0)


def test_parse_credits_very_large_values() -> None:
    """Very large integers should parse cleanly without overflow."""
    assert parse_credits("tuition for 999999999999 credits and 1000000 retake") == (
        999_999_999_999,
        1_000_000,
    )


@pytest.mark.xfail(
    strict=True,
    reason="parse_credits only matches lowercase English 'retake', not Vietnamese 'học lại'",
)
def test_parse_credits_vietnamese_text() -> None:
    """Vietnamese phrasing such as 'học lại' should be recognized as retake credits."""
    assert parse_credits("học phí 18 tín chỉ và 2 học lại") == (18, 2)


@pytest.mark.xfail(
    strict=True,
    reason="parse_credits raises TypeError in re.search instead of InvalidRequest on non-str input",
)
@pytest.mark.parametrize("bad_input", [None, 123, ["18"]])
def test_parse_credits_wrong_types(bad_input: object) -> None:
    """Non-string inputs should raise InvalidRequest instead of crashing with TypeError."""
    with pytest.raises(InvalidRequest):
        parse_credits(bad_input)  # type: ignore[arg-type]
