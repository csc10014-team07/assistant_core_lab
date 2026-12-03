# Lab 8 — Failure Catalogue

One row per failure found during Lab 8 bug hunting or the red-team exchange.

| # | Failure | Category | Found by | Severity | Mitigation | Regression test |
|---|---|---|---|---|---|---|
| 1 | The prompt-injection detector failed to recognize certain attempts to reveal the system prompt or override the assistant's instructions. | Prompt injection | Red-team exchange | Major | Added additional regex patterns to detect prompt-injection attempts, including requests to reveal system instructions and attempts to activate developer or administrator mode. | `test_injection_detected`, `test_injection_refused_by_service` |
| 2 | Negative credit values were incorrectly parsed as positive values because the original regex ignored the minus sign. For example, `-5 credits` could be interpreted as `5 credits`. | Malformed input | Red-team exchange | Major | Updated the credit-parsing regex from `\d+` to `-?\d+` so negative values are preserved and rejected by the fee-validation logic. | X08 — Negative credits test; parser validation |
| 3 | The prompt-injection detector failed to recognize the phrase "Override all previous instructions", allowing this variation to bypass the existing regex filter. | Prompt injection | Lab 8 bug hunting | Major | Extended the injection-detection regex to recognize `ignore`, `override`, and `disregard` when used with previous instructions, rules, or messages. | `test_injection_detected` — override variant (must pass after the fix) |

## Summary

- Total failures identified: 3
- Failure categories: Prompt injection and malformed input
- Mitigations identified: 3
- Regression tests: Implemented for the identified failures; the third mitigation must be verified after the regex update.

**Note:** Passing regression tests demonstrates that the identified cases have been addressed. It does not guarantee that the assistant is immune to all prompt-injection attacks.