from fastapi.testclient import TestClient

from app import main

client = TestClient(main.app)


def test_health():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_chat_returns_reply(monkeypatch):
    seen = {}

    def fake_ask(messages):
        seen["messages"] = messages
        return "Hello from EMMETT"

    monkeypatch.setattr(main, "ask_claude", fake_ask)
    response = client.post("/api/chat", json={"messages": [{"role": "user", "content": "Hi"}]})
    assert response.status_code == 200
    assert response.json() == {"reply": "Hello from EMMETT"}
    assert seen["messages"] == [{"role": "user", "content": "Hi"}]


def test_chat_rejects_assistant_last(monkeypatch):
    monkeypatch.setattr(main, "ask_claude", lambda m: "unused")
    response = client.post("/api/chat", json={"messages": [{"role": "assistant", "content": "Hi"}]})
    assert response.status_code == 422


def test_chat_refusal(monkeypatch):
    def refuse(messages):
        raise main.ClaudeRefusal()

    monkeypatch.setattr(main, "ask_claude", refuse)
    response = client.post("/api/chat", json={"messages": [{"role": "user", "content": "Hi"}]})
    assert response.status_code == 422


def test_front_end_served():
    response = client.get("/")
    assert response.status_code == 200
    assert "EMMETT" in response.text
