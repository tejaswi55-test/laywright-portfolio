import pytest

@pytest.mark.api
def test_get_post_returns_expected_record(api_client):
    response = api_client.get_post(1)
    assert response.status == 200
    body = response.json()
    assert body["id"] == 1
    assert "title" in body
    assert "body" in body

@pytest.mark.api
def test_get_posts_returns_collection(api_client):
    response = api_client.get_posts()
    assert response.status == 200
    body = response.json()
    assert isinstance(body, list)
    assert len(body) > 0

@pytest.mark.api
def test_create_post_returns_submitted_fields(api_client):
    payload = {"title": "QA automation test", "body": "Created by Playwright API test", "userId": 1}
    response = api_client.create_post(payload)
    assert response.status == 201
    body = response.json()
    assert body["title"] == payload["title"]
    assert body["body"] == payload["body"]
