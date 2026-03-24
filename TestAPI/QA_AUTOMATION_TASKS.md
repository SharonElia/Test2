# QA Automation Task List

This document tracks the upcoming and ongoing QA automation tasks needed to scale and maintain the 5-layer API testing framework.

## 1. Test Coverage Expansion
- [ ] Implement `PUT` (Update) endpoint layers and tests.
- [ ] Implement `DELETE` endpoint layers and tests.
- [ ] Add negative test cases (e.g., 400 Bad Request, 401 Unauthorized, 404 Not Found).
- [ ] Implement Data-Driven Testing using `@pytest.mark.parametrize` for boundary value analysis.

## 2. Environment & Configuration Management
- [ ] Create a `config.py` or `.env` file to manage different environments (Dev, Staging, Prod).
- [ ] Ensure `base_url` and `api_key` are dynamically loaded from environment variables rather than hardcoded.

## 3. Reporting & Logging
- [ ] Integrate reporting tools (e.g., `pytest-html` or `Allure Reports`) for visual test run summaries.
- [ ] Add a custom logger to log HTTP request/response payloads to a file instead of the console.

## 4. Test Data Management
- [ ] Create factories or builders for generating dynamic test payloads.
- [ ] Implement robust teardown scripts (database cleanup or API delete calls) to ensure test data does not pollute the environment.

## 5. CI/CD Integration
- [ ] Create a GitHub Actions or Jenkins pipeline file to run the Pytest suite automatically on pull requests.
- [ ] Add linting (`flake8`, `black`) and type checking (`mypy`) into the pipeline.

## 6. Framework Optimization
- [ ] Add `pytest-xdist` to the `requirements.txt` and configure it for parallel test execution to speed up the test suite.
- [ ] Implement generic retry mechanisms in the `api_client` for handling flaky network timeouts.
