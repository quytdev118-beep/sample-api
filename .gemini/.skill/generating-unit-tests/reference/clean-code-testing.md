# Clean Code Testing Standards

## 1. Strict Naming Convention & Grouping
- **Naming:** You MUST strictly follow this exact naming pattern for every test function: `test_[method]_[when_condition]_[should_expected_result]`.
  *Example:* `test_process_payment_when_balance_is_low_should_raise_value_error`
- **Grouping:** Group related tests inside a class (e.g., `class TestUserProfile:`).

## 2. Test Behavior, Not Implementation
Tests should verify WHAT the code does, not HOW it does it.
- **Bad:** `assert 2 + 3 == 5` (Testing python's math capability)
- **Good:** `assert add(2, 3) == 5` (Testing the behavior of the target method)

## 3. Deterministic Execution
Tests must produce the exact same result every single time.
- If the method uses randomness, use `random.seed()` in the Arrange step.
- If the method relies on current time, mock the datetime library.

## 4. Single Aspect per Test
Each test should verify a SINGLE aspect of the functionality. Do not cram multiple assertions for different logical paths into one test.

## 5. AAA Pattern (Structure)
Visually separate the **Arrange**, **Act**, and **Assert** phases using **logical whitespace** (blank lines).
- **Comments:** Explicit `# Arrange`, `# Act`, `# Assert` comments are OPTIONAL. Only use them if the test logic is exceptionally complex.
- **Goal:** The structure should be clear at a glance without needing textual labels.

## 6. Async Testing (Pytest-Anyio)
- **Decorator:** Every async test function MUST be decorated with `@pytest.mark.anyio`.
- **Mocks:** Use `AsyncMock` for any method that is awaited (e.g., `mock_session.commit`, `mock_session.refresh`).
- **Syntax:** Ensure `await` is used correctly for all asynchronous calls in both `# Act` and `# Assert` steps.