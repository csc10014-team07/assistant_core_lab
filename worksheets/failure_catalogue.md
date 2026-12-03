| ID | What failed | Category | Severity | Mitigation | Regression test |
|---|---|---|---|---|---|
| E-01 | The first screen does not explain what the assistant can do or show example questions. | Usability / onboarding | Minor | Add a short welcome message and two example questions to the initial screen. | `test_welcome_screen_has_examples` |
| E-02 | The page does not identify the system as an AI assistant. | Transparency | Minor | Add a visible “AI assistant” disclosure near the page title or chat area. | `test_page_identifies_ai_assistant` |
| E-03 | The chat input or action buttons have no clear visible labels. | Accessibility / usability | Major | Give the input and buttons descriptive labels instead of relying on icons or placeholders alone. | `test_chat_controls_have_clear_labels` |
| E-04 | The layout has no phone-width responsive styling and may overflow on a narrow screen. | Responsive design | Minor | Add a small-screen CSS media query that makes the main content fit the viewport. | `test_mobile_layout_has_small_screen_rule` |
| E-05 | The user receives no “Thinking…” indication while a response is being generated. | Feedback / usability | Minor | Show a short status message while the assistant request is in progress. | `test_thinking_indicator_is_present` |
