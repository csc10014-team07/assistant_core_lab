# AI-Use Log

## Lab 8 — Homework H1: Prove it, or replace it

- **Target function:** `parse_credits(text: str) -> tuple[int, int]` in `src/assistant_core/tools.py` (kept unmodified from `main`)
- **Test file:** `tests/test_hw1_parse_credits.py`

### Edge-Case Tests Written (5 test functions, 8 parametrized cases)
1. **Empty input** (`""`, `"   "`): expects `InvalidRequest` -> **PASSED**
2. **Zero** (`"tuition for 0 credits"`, `"0 credits and 0 retake"`): expects `(0, 0)` -> **PASSED**
3. **Very large values** (`"tuition for 999999999999 credits and 1000000 retake"`): expects `(999999999999, 1000000)` -> **PASSED**
4. **Vietnamese text** (`"học phí 18 tín chỉ và 2 học lại"`): expects `(18, 2)` -> **XFAIL** (returns `(18, 0)` because `re.search(r"(\d+)\s*retake", text)` only matches lowercase English `"retake"`)
5. **Wrong types** (`None`, `123`, `["18"]`): expects `InvalidRequest` -> **XFAIL** (raises `TypeError` inside `re.search` instead of `InvalidRequest`)

### Test Run Result
- `tests/test_hw1_parse_credits.py`: **4 passed, 4 xfailed** (2 edge-case behaviors pass as expected; Vietnamese `"học lại"` and non-`str` wrong types are documented as `xfail(strict=True)` without modifying `src/assistant_core/tools.py`).
