import pytest
from utils.assertions import (
    assert_status, assert_json_has_keys,
    assert_field_value, assert_matches_schema
)

POST_SCHEMA = {
    "type": "object",
    "properties": {
        "id": {"type": "number"},
        "title": {"type": "string"},
        "body": {"type": "string"},
        "userId": {"type": "number"}
    },
    "required": ["id", "title", "body", "userId"]
}

class TestPosts:

    @pytest.mark.parametrize("post_id", [1, 2, 5, 10])
    def test_get_post_by_id(self, client, post_id):
        response = client.get(f"/posts/{post_id}")
        assert_status(response, 200)
        assert_json_has_keys(response, ["id", "title", "body", "userId"])
        assert_field_value(response, "id", post_id)
        assert_matches_schema(response, POST_SCHEMA)

    def test_create_post(self, client, test_data):
        payload = test_data["new_post"]
        response = client.post("/posts", json=payload)
        assert_status(response, 201)
        assert_field_value(response, "title", payload["title"])
        assert_json_has_keys(response, ["id"])

    def test_get_all_posts_returns_list(self, client):
        response = client.get("/posts")
        assert_status(response, 200)
        assert isinstance(response.json(), list)
        assert len(response.json()) > 0
