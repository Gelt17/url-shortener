def test_create_short_links(client):
    response = client.post("/shorten", json={"original_url": "http://example.com"})
    assert response.status_code == 201
    data = response.json()
    assert "short_id" in data
    assert data["original_url"] == "http://example.com/"
    assert data["clicks"] == 0

def test_redirect_and_count(client):
    create_resp = client.post("/shorten", json={"original_url": "https://python.org"})
    short_id = create_resp.json()["short_id"]

    redirect_resp = client.get(f"{short_id}", follow_redirects=False)
    assert redirect_resp.status_code == 307
    assert redirect_resp.headers["location"] == "https://python.org/"

    stats_resp = client.get(f"/stats/{short_id}")
    assert stats_resp.status_code == 200
    assert stats_resp.json()["clicks"] == 1


def test_nonexistent_link(client):
    resp = client.get("/nonexistent")
    assert resp.status_code == 404

def test_stats_nonexistent(client):
    resp = client.get("/stats/nonexistent")
    assert resp.status_code == 404