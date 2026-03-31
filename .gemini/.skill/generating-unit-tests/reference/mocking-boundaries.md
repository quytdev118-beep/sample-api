# Mocking & Isolation Strategy

## 1. Setup and Teardown (The Pytest Way)

Do not manually create and delete resources in every test. Use Pytest fixtures with `return` for simple mocks/data, and `yield` for resources requiring cleanup.

```python
# Use return for simple mocks/data
@pytest.fixture
def mock_session():
    return AsyncMock(spec=AsyncSession)

# Use yield for resources requiring teardown
@pytest.fixture 
def fresh_dataset():
    dataset = create_dataset() # Setup
    yield dataset
    dataset.cleanup() # Teardown
```

## 2. Strict Mocks (Preventing Mock Drift)
Always restrict mocks to the public interface of the real object they are replacing.
- Use `spec=RealClass` or `autospec=True` when creating `Mock`, `MagicMock`, or `AsyncMock`.
- This ensures the test will fail if the code attempts to call a method that doesn't actually exist on the real object.

```python
# GOOD: The mock is restricted to the AsyncSession interface
mock_session = AsyncMock(spec=AsyncSession)

# BAD: The mock allows any method call
mock_session = AsyncMock()
```

## 3. Dependency Injection over Patching

If the target class accepts dependencies via its constructor (Dependency Injection), **DO NOT use `@patch`**. Create a strict `MagicMock()` and inject it directly.

```python
def test_create_user_when_valid_should_return_true():
    mock_db = MagicMock(spec=DatabaseInterface)
    mock_db.insert_user.return_value = True

    service = UserService(db=mock_db)
    result = service.create_user("John", "john@example.com")
```

## 4. Parameterization

To test multiple scenarios (edge cases, invalid inputs) without violating the Single Aspect rule, use `@pytest.mark.parametrize`.

```python
@pytest.mark.parametrize("age, expected", [ (25, "Adult"), (17, "Minor") ])
def test_check_age_when_called_should_return_correct_category(age, expected):
assert check_age_category(age) == expected
```