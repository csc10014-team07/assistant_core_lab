# AI-Use Log

## Lab 8 — Homework H1: Prove it, or replace it

- **Target function:** `parse_credits(text: str) -> tuple[int, int]` in `src/assistant_core/tools.py`
- **Test file:** `tests/test_hw1_parse_credits.py`

### Edge-Case Tests Written (5 test functions, 8 parametrized cases)
1. **Empty input** (`""`, `"   "`): expects `InvalidRequest`
2. **Zero** (`"tuition for 0 credits"`, `"0 credits and 0 retake"`): expects `(0, 0)`
3. **Very large values** (`"tuition for 999999999999 credits and 1000000 retake"`): expects `(999999999999, 1000000)`
4. **Vietnamese text** (`"học phí 18 tín chỉ và 2 học lại"`): expects `(18, 2)`
5. **Wrong types** (`None`, `123`, `["18"]`): expects `InvalidRequest`

### Initial Test Run Result (Before Fix)
- **4 passed, 4 failed**:
  - `test_parse_credits_vietnamese_text` failed: returned `(18, 0)` instead of `(18, 2)` because `re.search(r"(\d+)\s*retake", text)` only matched lowercase English `"retake"`.
  - `test_parse_credits_wrong_types` (3 cases: `None`, `123`, `["18"]`) failed: raised `TypeError` inside `re.search` instead of `InvalidRequest`.

### Fix Applied
Updated `parse_credits` in `src/assistant_core/tools.py`:
- Added an explicit `isinstance(text, str)` guard raising `InvalidRequest("Message must be a string.")`.
- Updated the retake regex to `r"(\d+)\s*(?:retake|học\s*lại)"` with `re.IGNORECASE` to support Vietnamese `"học lại"` and case-insensitive `"retake"`.

### Final Test Run Result (After Fix)
- All **8/8** cases in `tests/test_hw1_parse_credits.py` pass (verified alongside the full `pytest` suite).
