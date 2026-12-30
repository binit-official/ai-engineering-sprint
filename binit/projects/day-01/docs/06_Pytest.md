# Day 1 — pytest and Automated Testing

## 1. Objective

Develop a reliable automated test suite for the
marks-processing application.

The tests verify input validation, statistical
calculations, configurable thresholds and expected
error handling.

## 2. Testing Strategy

The application separates its business logic from
input/output operations.

This allows the processor to be tested independently
from the command-line interface and filesystem.

Unit tests verify individual components.

Integration tests verify interactions between
application components.

Regression tests protect existing functionality
against unintended changes.

## 3. pytest Configuration

The project uses pytest as a development dependency.

Configuration is maintained in pyproject.toml:

```toml
[tool.pytest.ini_options]
testpaths = ["tests"]
pythonpath = ["."]
```

This configuration defines the test discovery
directory and makes application modules importable.

## 4. Arrange, Act, Assert

Tests follow the AAA pattern.

Arrange prepares inputs and expected values.

Act executes the operation being tested.

Assert verifies expected behaviour.

## 5. Test Coverage Areas

The processor test suite covers:

- Normal valid records.
- Empty input.
- Invalid scores.
- Missing score fields.
- Duplicate scores.
- Custom passing thresholds.
- Invalid thresholds.
- Fractional averages.
- Numeric-string conversion.
- Zero scores.
- All-invalid datasets.
- Input preservation.
- Report invariants.

## 6. Floating-Point Comparisons

pytest.approx() supports comparisons using
numerical tolerances.

This is useful when testing statistical and
floating-point calculations.

## 7. Exception Testing

pytest.raises() verifies that an operation raises
an expected exception.

The processor must raise ValueError when the
passing threshold is invalid.

## 8. Test Execution

Execute the complete test suite:

```powershell
uv run --locked pytest -v
```

Execute a specific test file:

```powershell
uv run --locked pytest tests/test_processor.py -v
```

Stop after the first failure:

```powershell
uv run --locked pytest -x -v
```

Execute tests matching a keyword:

```powershell
uv run --locked pytest -k "invalid" -v
```

## 9. Test Quality Principles

- Use descriptive test names.
- Keep tests deterministic.
- Test observable behaviour.
- Cover valid and invalid scenarios.
- Include boundary conditions.
- Avoid dependencies between tests.
- Verify meaningful outcomes.
- Preserve test expectations during refactoring.

Passing all existing tests does not guarantee that
every possible behaviour has been tested.

## 10. AI Engineering Applications

Automated tests are useful for verifying:

- Dataset validation.
- Prompt construction.
- Model response parsing.
- Structured output validation.
- Retrieval filtering.
- Agent tool implementations.
- API error handling.
- Evaluation metric calculations.

AI systems may additionally require model evaluation,
statistical testing and monitoring because model
outputs can be nondeterministic.

## Official Reference

https://docs.pytest.org/

## 11. Fixtures

Fixtures provide reusable test data, dependencies
and application resources.

The @pytest.fixture decorator defines a fixture.

pytest supplies fixture values through matching
test-function parameter names.

The default function scope creates a separate
fixture instance for each test invocation.

Fixtures may depend on other fixtures.

Fixtures using yield can perform setup before
the test and cleanup afterward.

## 12. Parameterization

pytest.mark.parametrize executes a test function
with multiple input combinations.

Each combination is reported as a separate
test case.

Our processor tests cover boundaries including
0, 39.99, 40 and 100.

Additional cases verify invalid numerical values
and invalid threshold configurations.

## 13. Built-in Fixtures

### tmp_path

Provides a temporary directory for isolated
filesystem testing.

Used to create CSV inputs and inspect generated
JSON reports without modifying application data.

### capsys

Captures standard output and standard error.

Used to verify CLI messages and timing output.

### monkeypatch

Temporarily replaces dependencies during testing.

Used to replace perf_counter with predictable
values so execution timing can be tested
deterministically.

## 14. Test Suite Architecture

| File | Responsibility | Expected cases |
|---|---|---:|
| test_processor.py | Business logic and validation | 29 |
| test_cli.py | CSV-to-JSON integration | 7 |
| test_utilities.py | Decorators and generators | 5 |
| Total | Complete planned suite | 41 |

## 15. CLI Integration Testing

CLI tests invoke main() with an explicit list
of arguments.

Temporary files provide isolated input and output.

The tests verify:

- Successful JSON report generation.
- Custom passing thresholds.
- Invalid thresholds.
- Missing input files.
- Input-file protection.
- Help documentation.
- Missing required CSV columns.

## 16. Deterministic Testing

Tests should produce consistent results under
equivalent conditions.

External dependencies, clocks and network
services can introduce nondeterministic behaviour.

Monkeypatching allows dependencies to be replaced
with predictable test implementations.

## 17. Intentional Assertion Failure

A controlled assertion failure demonstrates
how pytest reports discrepancies between
expected and actual behaviour.

The happy-path test temporarily uses an
incorrect expected average.

After observing the failure, the correct
expected value of 60.75 is restored.

Failed tests can be rerun using:

```powershell
uv run --locked pytest --lf -v
```

The complete suite must pass before submission.

## 18. Test-Driven Development

TDD commonly follows three stages:

1. Red: Write a failing test.
2. Green: Implement the required behaviour.
3. Refactor: Improve the implementation while
   preserving passing tests.

## 19. Test Pass Rate vs Code Coverage

Test pass rate measures the percentage of
executed tests that pass.

Code coverage measures the source code exercised
during testing.

A high pass rate does not guarantee complete
coverage or absence of defects.

## 20. Final Verification

```powershell
uv run --locked pytest -v
uv run --locked ruff check .
uv run --locked ruff format --check .
```

The target is all discovered tests passing,
with no linting or formatting failures.

Actual results must be confirmed from terminal
execution before reporting completion.