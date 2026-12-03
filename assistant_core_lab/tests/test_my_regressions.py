from pathlib import Path
import re

APP_FILE = Path(__file__).resolve().parents[1] / "ui" / "app.py"


def app_source() -> str:
    assert APP_FILE.exists(), f"Could not find UI file: {APP_FILE}"
    return APP_FILE.read_text(encoding="utf-8")


def test_welcome_screen_has_examples():
    """The initial screen explains capabilities and gives example questions."""
    source = app_source().lower()
    assert any(word in source for word in ("what can i help", "i can help", "ask me"))
    assert any(word in source for word in ("example questions", "try asking", "for example"))


def test_page_identifies_ai_assistant():
    """The page clearly discloses that the user is chatting with an AI assistant."""
    source = app_source().lower()
    assert "ai assistant" in source or "artificial intelligence assistant" in source


def test_chat_controls_have_clear_labels():
    """The chat input and submit action use visible, descriptive labels."""
    source = app_source()
    # At least one labelled text input and one labelled button should be present.
    input_is_labelled = re.search(
        r"st\.(?:text_input|text_area)\(\s*(['\"])(?!\s*\1)[^'\"]+\1",
        source,
    )
    button_is_labelled = re.search(
        r"st\.button\(\s*(['\"])(?!\s*\1)[^'\"]+\1",
        source,
    )
    assert input_is_labelled, "Chat input should have a descriptive visible label."
    assert button_is_labelled, "Action button should have a descriptive visible label."


def test_mobile_layout_has_small_screen_rule():
    """The UI defines a narrow-screen rule so content can fit phone-width windows."""
    source = app_source().lower()
    assert "@media" in source and "max-width" in source, (
        "Add a CSS @media rule with max-width for phone-sized screens."
    )


def test_thinking_indicator_is_present():
    """The UI contains a visible waiting indicator for an in-progress answer."""
    source = app_source().lower()
    assert "thinking" in source, 'Show a "Thinking…" message while waiting for a reply.'
