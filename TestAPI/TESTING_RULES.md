# TestAPI Testing Rules

These rules apply specifically to the `TestAPI` automated framework:

1. **Class-Based Testing**: All tests must be organized logically within test classes (e.g., `class TestDataAPI:`). Do not write bare test functions at the module level.
2. **Start and Close Control**: Each test class must trigger a setup (start) and teardown (close) lifecycle. This is enforced universally via an `autouse=True` fixture scoped at the `class` level in `tests/conftest.py`. Do not manually duplicate class setups unless specifically required.
3. **Mocks**: Keep external outbound HTTP calls mocked via `unittest.mock.patch` where applicable to ensure fast, deterministic tests.
@pytest.fixture should be separate from the test class.
in test class keep only response_model and assertions.
mock should be in mock_conftest.py
should create requriment.txt for dependencies.