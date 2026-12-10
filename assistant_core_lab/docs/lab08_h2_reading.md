# Lab 8 — Homework H2: Reading Reflection

**Reading:** `pytest` *Get started* & OWASP Top 10 for LLM Applications (*LLM01: Prompt Injection*)

**Two-sentence reflection:**
One attack I had not thought of is **indirect prompt injection**, where an attacker hides malicious instructions inside external or retrieved documents (rather than the user's direct message) to hijack the model's output or trick it into citing fake policies. In our assistant, the `"answer only from sources"` system prompt combined with the deterministic `parse_draft` grounding check (which rejects any citation not in the retrieved source IDs) and deterministic code-only fee calculation in `tools.py` would stop this attack from fabricating sources or altering tuition amounts.
