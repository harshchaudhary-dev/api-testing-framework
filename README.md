# API Testing Framework

A structured API automation framework built with Python, pytest, and requests, demonstrating a three-layer assertion strategy against a public REST API.

![API Test Suite](https://github.com/harshchaudhary-dev/api-testing-framework/actions/workflows/api-tests.yml/badge.svg)

---

## Overview

This project tests the JSONPlaceholder REST API with a focus on:

- **Status code validation** — correct HTTP codes for success and failure paths
- **Schema validation** — response structure verified against JSON schemas
- **Data integrity** — field values matched against expected inputs
- **Negative testing** — invalid inputs and missing resources handled correctly

Tests are organized using fixtures, a reusable API client, and externalized test data to keep test logic clean and maintainable.

---

## Tech Stack

| Tool         | Purpose                          |
|--------------|----------------------------------|
| Python 3.11  | Core language                    |
| pytest       | Test runner and assertions       |
| requests     | HTTP client                      |
| jsonschema   | Response schema validation       |
| GitHub Actions | Continuous integration         |

---

## Project Structure

```text
api-testing-framework/
├── .github/workflows/   # CI pipeline
├── tests/               # Test suites
│   ├── conftest.py      # Shared fixtures
│   ├── test_posts.py    # Positive path tests
│   └── test_negative.py # Edge and failure cases
├── utils/               # Reusable framework code
│   ├── api_client.py    # HTTP client wrapper
│   └── assertions.py    # Custom assertion helpers
├── data/                # Externalized test data
├── reports/             # Generated HTML reports
├── requirements.txt
├── pytest.ini
└── README.md
