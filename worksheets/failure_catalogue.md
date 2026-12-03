
| ID | What failed / expected behaviour | Category | Severity | Mitigation | Regression test |
|---|---|---|---|---|---|
| E-01 | The first screen does not explain what the assistant can do or show example questions. It should show a short introduction and examples. | Usability | Minor | Add a welcome message and example questions to the home page. | `test_welcome_screen_shows_examples` |
| E-02 | The page does not clearly identify itself as an AI assistant. It should display an AI-assistant notice. | Transparency | Minor | Add a visible “AI assistant” label to the page. | `test_page_identifies_ai_assistant` |
| E-03 | Empty or excessively long messages are accepted or cause an error. They should be rejected safely. | Input validation | Major | Validate message length at the API boundary (for example, minimum 1 and maximum 2000 characters). | `test_empty_and_oversized_input_rejected` |
| E-04 | Answers based on documents do not show their sources. They should include source information. | Reliability / transparency | Major | Return retrieved source references with the answer and display them in the UI. | `test_document_answer_includes_sources` |
| E-05 | When the assistant cannot answer, it does not tell the user where to get help. It should provide a relevant contact or support route. | Usability / escalation | Minor | Add a standard escalation message to “I don't know” responses. | `test_unknown_answer_gives_escalation_contact` |
