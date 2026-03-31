---
name: generating-unit-tests
description: Generates isolated, deterministic pytest unit tests for public methods in a Python file. Use when tasked to write or update unit tests for a specific python file.
user-invocable: true
allowed-tools: [analyze_public_methods, run_pytest]
---
# Python Unit Test Generator (Pytest Best Practices)

## Execution Workflow

Copy this exact checklist and track your progress in your response:

## Execution Workflow

Copy this exact checklist and track your progress in your response:

```text
Task Progress:
- [ ] Step 1: Scan <target_file.py> for PUBLIC methods using scripts/analyze_public_methods.py
- [ ] Step 2: Read standards from reference/clean-code-testing.md and reference/mocking-boundaries.md
- [ ] Step 3: Initialize tests/test_<target_file>.py with imports and fixtures
- [ ] Step 4: Generate tests for Method 1 -> Validate via scripts/run_pytest.sh -> Fix if needed
- [ ] Step 5: Generate tests for Method 2 -> Validate via scripts/run_pytest.sh -> Fix if needed
... (Iterate through all identified public methods)
- [ ] Step X: Final code review and cleanup
```

**Step 1: Scan for Public Methods**
Run `python scripts/analyze_public_methods.py <file_path>`. Ignore private/magic methods. This script provides your To-Do list.

**Step 2: Read Standards**
You MUST read the following guides before writing any code:

- `reference/clean-code-testing.md` (For Naming, Determinism, and Assertions)
- `reference/mocking-boundaries.md` (For Dependency Injection and Fixtures)
- `reference/test-code-quality.md` (For Type Hinting, Docstrings, and Clean Test Code)

**Step 3 & Beyond: Iterative Generation (The Loop)**
For each public method on your To-Do list:

1. **Consolidate:** If testing multiple input scenarios, DO NOT write separate functions. Use `@pytest.mark.parametrize`.
2. **Isolate:** Use `@pytest.fixture`. Use `return` for simple data/mocks; use `yield` only if teardown logic is required.
3. **Validate:** Write the test, run `bash scripts/run_pytest.sh tests/test_<filename>.py`, and fix any errors automatically before proceeding to the next method. Only present the final passing code to the user.
