#!/bin/bash
# Ensures the agent runs pytest with clear output, coverage, and strict traceback

TEST_TARGET="$1"
SOURCE_FILE="$2"

if [ -z "$TEST_TARGET" ]; then
    echo "Error: Must provide a test file target (e.g., tests/test_importer.py)" >&2
    exit 1
fi

echo "Running tests for: $TEST_TARGET"

# If a source file is provided, run with coverage. Otherwise, run normal pytest.
if [ -n "$SOURCE_FILE" ]; then
    echo "Checking coverage against: $SOURCE_FILE"
    python -m pytest "$TEST_TARGET" -v --tb=short --cov="$SOURCE_FILE" --cov-report=term-missing
else
    python -m pytest "$TEST_TARGET" -v --tb=short
fi

# Capture the exit code of pytest
PYTEST_EXIT_CODE=$?

if [ $PYTEST_EXIT_CODE -eq 0 ]; then
    echo -e "\nSUCCESS: All tests passed."
    echo "AGENT INSTRUCTION: Review the coverage report above. If any lines in the target method are missing coverage, write additional tests for those specific branches."
else
    echo -e "\nFAILURE: Tests failed."
    echo "AGENT INSTRUCTION: Review the traceback above, fix the code in the test file, and run this script again."
fi