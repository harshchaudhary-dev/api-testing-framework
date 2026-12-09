import pytest
import json
from utils.api_client import APIClient

BASE_URL = "https://jsonplaceholder.typicode.com"

@pytest.fixture(scope="session")
def client():
    return APIClient(BASE_URL)

@pytest.fixture(scope="session")
def test_data():
    with open("data/test_data.json") as f:
        return json.load(f)
