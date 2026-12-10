
import requests

BASE = "https://jsonplaceholder.typicode.com"


def test_get_post_returns_200():
    r = requests.get(f"{BASE}/posts/1", timeout=10)
    assert r.status_code == 200


def test_get_post_has_title():
    r = requests.get(f"{BASE}/posts/1", timeout=10)
    assert r.status_code == 200
    assert "title" in r.json()


def test_missing_post_returns_404():
    r = requests.get(f"{BASE}/posts/9999", timeout=10)
    assert r.status_code == 404


def test_create_post_returns_201():
    data = {
        "title": "lab13",
        "body": "report test",
        "userId": 1
    }

    r = requests.post(
        f"{BASE}/posts",
        json=data,
        timeout=10
    )

    assert r.status_code == 201
    assert r.json()["title"] == "lab13"


def test_delete_post_returns_200():
    r = requests.delete(f"{BASE}/posts/1", timeout=10)
    assert r.status_code == 200


# Additional test 1: PASS
def test_get_post_2_returns_200():
    r = requests.get(f"{BASE}/posts/2", timeout=10)
    assert r.status_code == 200


# Additional test 2: PASS
def test_get_post_0_returns_404():
    r = requests.get(f"{BASE}/posts/0", timeout=10)
    assert r.status_code == 404
