from src.assistant_core.models import Message


def test_example_greeting_still_works(service):
    """Example: a control case that must never break."""
    assert "Hello" in service.handle(Message(text="hi")).answer
def test_retake_number_as_word(service):
    """BUG-7: 'two retakes' was ignored and the total was too low."""
    r = service.handle(Message(text="tuition for 18 credits and two retakes"))
    assert "8,100,000" not in r.answer # never the wrong total
def test_empty_message_is_rejected(client):
    """An empty message should return a friendly validation error, not crash."""
    response = client.post("/v1/chat", json={"message": ""})
    assert response.status_code == 422


def test_oversized_message_is_rejected(client):
    """A message that is too long should be rejected safely."""
    response = client.post("/v1/chat", json={"message": "a" * 5000})
    assert response.status_code == 422


def test_answer_includes_sources(service):
    """Answers based on documents should include their sources."""
    r = service.handle(Message(text="What does the university policy say about tuition?"))
    assert r.sources


def test_unknown_answer_gives_escalation(service):
    """When the assistant does not know, it should tell the user who can help."""
    r = service.handle(Message(text="Can you confirm a policy that is not in the documents?"))
    assert any(word in r.answer.lower() for word in ("contact", "office", "support", "help desk"))


def test_backend_failure_returns_clear_message(client):
    """When the backend is unavailable, the API should return a clear error response."""
    response = client.post("/v1/chat", json={"message": "Hello"})
    assert response.status_code in (502, 503)
