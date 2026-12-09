import pytest
from utils.assertions import assert_status

class TestNegativeCases:

    def test_get_nonexistent_post_returns_404(self, client):
        response = client.get("/posts/99999")
        assert_status(response, 404)

    def test_get_invalid_endpoint_returns_404(self, client):
        response = client.get("/invalid-endpoint")
        assert_status(response, 404)

    @pytest.mark.parametrize("bad_id", ["abc", "-1", "0.5"])
    def test_get_post_with_invalid_id(self, client, bad_id):
        response = client.get(f"/posts/{bad_id}")
        assert response.status_code in [400, 404], \
            f"Unexpected status {response.status_code} for id={bad_id}"
