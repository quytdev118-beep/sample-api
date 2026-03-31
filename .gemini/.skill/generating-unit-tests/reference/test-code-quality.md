# Test Code Quality (Tests as Production Code)

Unit test code MUST be treated with the same rigor and standards as production code. High-quality tests are maintainable, readable, and robust.

## 1. Clean Code Principles in Tests

- **No Magic Numbers/Strings:** Use descriptive constants or variables instead of hardcoded values.
- **DRY (Don't Repeat Yourself):** Extract common setup logic into fixtures or helper methods. However, prioritize **DAMP (Descriptive And Meaningful Phrases)** over DRY if DRY makes the test harder to read.
- **Naming:** Follow the project's naming conventions for variables and helper functions (snake_case).

## 2. Type Hinting

Every test function and fixture MUST have proper type hints for arguments and return types, just like production code.

```python
@pytest.fixture
def mock_session() -> AsyncMock:
    return AsyncMock(spec=AsyncSession)

@pytest.mark.anyio
async def test_method_when_condition_should_result(mock_session: AsyncMock) -> None:
    ...
```

## 3. No Comments or Docstrings

- **Self-Documenting Code:** Tests MUST be entirely self-documenting. Use expressive names for classes, functions, and variables to explain "why" and "what".
- **No Docstrings:** Do NOT use docstrings in test classes or functions.
- **No Internal Comments:** Do NOT use comments (including `# Arrange`, `# Act`, `# Assert`) inside test methods.
- **No Section Headers:** Do NOT use comments as section headers (e.g., `# --- method_name() ---`).

## 4. Robust Assertions & Logic
- **Focus on the Contract, not the Implementation:** Tests should verify *what* the code does, not *how* it does it.
- **Surgical Assertions:** Assert ONLY the fields relevant to the specific logical path. Do not assert on unrelated fields just because they are there. This prevents brittle tests when unrelated schema changes occur.
- **Check Side-Effects:** For service methods, verify both the returned value AND that the necessary interactions (like `session.commit()`) occurred.
- **Specific Exception Validation:** When using `pytest.raises`, do not just verify the exception type. You MUST verify the specific error message or code to ensure the test fails for the exact expected reason.

## 5. Self-Documenting Structure
- Use **logical whitespace** (blank lines) to separate the three phases (Arrange, Act, Assert).
- The visual separation alone should make the test's structure obvious.
- **Descriptive Variables:** Use named variables (e.g., `expected_player_id`) instead of raw values.

## 6. Test Data Management (Factory Pattern)
- **Use Factories:** Do not use hardcoded stubs. Create helper functions with optional arguments (a simple "Factory") so tests can override only the fields they care about.
- This keeps the `Arrange` block clean while providing flexibility for different test scenarios.
- Avoid large, inline dictionaries or objects within the test method; delegate them to fixtures or factory helpers.
