import requests

BASE = "http://127.0.0.1:5000"

def test_status():
    r = requests.get(f"{BASE}/status", timeout=5)
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}

def test_sum_valid():
    r = requests.get(f"{BASE}/sum", params={"a": "2", "b": "3"}, timeout=5)
    assert r.status_code == 200
    assert r.json().get("result") == 5.0

def test_sum_missing_param():
    r = requests.get(f"{BASE}/sum", params={"a": "2"}, timeout=5)
    assert r.status_code == 400

def test_sum_invalid_param():
    r = requests.get(f"{BASE}/sum", params={"a": "x", "b": "3"}, timeout=5)
    assert r.status_code == 400
