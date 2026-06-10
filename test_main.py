from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy", "service": "log-analyzer"}

def test_analyze_single_log_success():
    payload = {"log_line": "2026-06-10 16:35:09 ERROR [nginx] Connection refused from 192.168.1.50"}
    response = client.post("/analyze/log", json=payload)
    assert response.status_code == 200
    data = response.json()["data"]
    assert data["level"] == "ERROR"
    assert data["service"] == "nginx"
    assert data["is_critical"] is True
    assert "192.168.1.50" in data["message"]

def test_analyze_batch_logs():
    payload = {
        "log_lines": [
            "2026-06-10 10:00:00 INFO [app] Started successfully",
            "2026-06-10 10:05:00 ERROR [db] Connection timeout",
            "This is a malformed log line"
        ]
    }
    response = client.post("/analyze/batch", json=payload)
    assert response.status_code == 200
    stats = response.json()["statistics"]
    assert stats["total"] == 3
    assert stats["INFO"] == 1
    assert stats["ERROR"] == 1
    assert stats["unparsed"] == 1