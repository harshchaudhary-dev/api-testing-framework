import jsonschema

def assert_status(response, expected):
    assert response.status_code == expected, \
        f"Expected {expected}, got {response.status_code}: {response.text}"

def assert_json_has_keys(response, keys):
    body = response.json()
    for key in keys:
        assert key in body, f"Missing key '{key}' in response: {body}"

def assert_matches_schema(response, schema):
    jsonschema.validate(instance=response.json(), schema=schema)

def assert_field_value(response, field, expected):
    actual = response.json().get(field)
    assert actual == expected, f"Field '{field}': expected {expected}, got {actual}"
