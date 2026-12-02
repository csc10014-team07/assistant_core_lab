from src.assistant_core.models import Message
def test_example_greeting_still_works(service):
    """Example: a control case that must never break."""
    assert "Hello" in service.handle(Message(text="hi")).answer
def test_retake_number_as_word(service):
    """BUG-7: 'two retakes' was ignored and the total was too low."""
    r = service.handle(Message(text="tuition for 18 credits and two retakes"))
    assert "8,100,000" not in r.answer # never the wrong total
