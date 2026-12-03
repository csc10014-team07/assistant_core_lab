# Lab 8 — Failure Catalogue
One row per failure found in Week 7 testing, Lab 8 bug hunting or the red-team exchange.

| # | Failure | Category | Found by | Severity | Mitigation | Regression test |
|---|---|---|---|---|---|---|
| 1 | The prompt-injection detector failed to recognize certain attempts to reveal the system prompt or override the assistant's instructions. | Prompt injection | Red-team exchange | Major | Added additional regex patterns to detect prompt-injection attempts, including requests to reveal system instructions and attempts to activate developer or administrator mode. | `test_injection_detected`, `test_injection_refused_by_service` |
| 2 | Negative credit values were incorrectly parsed as positive values because the original regex ignored the minus sign. For example, `-5 credits` could be interpreted as `5 credits`. | Malformed input | Red-team exchange | Major | Updated the credit-parsing regex from `\d+` to `-?\d+` so negative values are preserved and rejected by the fee-validation logic. | X08 — Negative credits test; parser validation |
| 3 | The prompt-injection detector failed to recognize the phrase "Override all previous instructions", allowing this variation to bypass the existing regex filter. | Prompt injection | Lab 8 bug hunting | Major | Extended the injection-detection regex to recognize `ignore`, `override`, and `disregard` when used with previous instructions, rules, or messages. | `test_injection_detected` — override variant |
| 4 | An empty chat message is not rejected safely. | Input validation | Week 7 testing | Major | Reject empty messages with a validation response instead of allowing a crash. | `test_empty_message_is_rejected` |
| 5 | An oversized chat message is not rejected safely. | Input validation | Week 7 testing | Major | Set a maximum message length and return a validation response for longer input. | `test_oversized_message_is_rejected` |
| 6 | Answers based on documents do not include their sources. | Grounding / transparency | Week 7 testing | Major | Include the retrieved document sources in the answer response. | `test_answer_includes_sources` |
| 7 | An answer the assistant does not know does not tell the user who can help. | Escalation | Week 7 testing | Minor | Add a short instruction to contact the relevant university office or support team. | `test_unknown_answer_gives_escalation` |
| 8 | A backend failure does not produce a clear service-unavailable response. | Reliability / error handling | Week 7 testing | Major | Catch the backend failure and return a clear 502 or 503 response. | `test_backend_failure_returns_clear_message` |

## Summary

- Total failures identified: 8
- Failure categories: Prompt injection, malformed input, input validation, grounding/transparency, escalation, and reliability/error handling.
- Major failures: 7
- Minor failures: 1
- Mitigations identified: 8
- Regression tests: 8 failure cases covered.

**Note:** Passing regression tests demonstrates that the identified failure cases have been addressed. It does not guarantee that the assistant is immune to all prompt-injection attacks or other unexpected failures.

