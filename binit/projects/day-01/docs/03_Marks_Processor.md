# Day 1 — Marks Processor

## 1. Objective

Implement a reusable data-processing module that validates
student marks and calculates structured summary statistics.

The module demonstrates:

- Function-based architecture.
- Separation of concerns.
- Defensive programming.
- Input validation.
- Exception handling.
- List comprehensions.
- Generator expressions.
- Assignment expressions.
- Keyword-only parameters.
- Professional type hints.
- TypedDict.
- Professional docstrings.
- Behaviour verification.
- Time and space complexity analysis.

The processing module is designed to remain independent
of file operations and command-line interaction.

---

## 2. Interface Contract

An interface contract defines what a function accepts,
what it returns and how it behaves under different
conditions.

The required website interface is:

```python
process_records(rows: list[dict]) -> dict
```

Our enhanced implementation is:

```python
def process_records(
    rows: list[dict[str, object]],
    *,
    min_score: float = 40.0,
) -> ProcessorReport:
```

The optional keyword-only parameter min_score
configures the inclusive passing threshold.

Its default value is 40.0.

The more precise type annotations improve the
documentation of the existing interface.

### Input Contract

The function accepts a list of dictionaries containing
raw student scores.

Example:

```python
rows = [
    {"name": "Aman", "score": 82},
    {"name": "Riya", "score": 39},
    {"name": "Neha", "score": "40"},
    {"name": "Kabir", "score": -5},
]
```

The function expects each input record to be a dictionary.

The score field may contain valid or invalid values.

### Output Contract

| Field | Type | Description |
|---|---|---|
| count | int | Number of valid records |
| avg | float or None | Average of valid scores |
| passed | int | Number of passing records |
| failed | int | Number of failing records |
| skipped | int | Number of invalid records |

Example:

```python
{
    "count": 3,
    "avg": 53.666666666666664,
    "passed": 2,
    "failed": 1,
    "skipped": 1,
}
```

---

## 3. Application Architecture

The processor separates validation and statistical
calculations into independent functions.

```text
Raw Input Records
        |
        v
process_records()
        |
        v
parse_score()
        |
        v
Valid Scores
        |
        v
Statistical Calculations
        |
        v
ProcessorReport
```

### parse_score()

Responsible for:

- Checking input types.
- Converting numeric values.
- Rejecting invalid values.
- Returning a valid float or None.

### process_records()

Responsible for:

- Validating the passing threshold.
- Extracting valid scores.
- Calculating summary statistics.
- Counting skipped records.
- Returning a structured report.

Neither function performs file operations or prints
results internally.

---

## 4. Input Validation

Raw datasets may contain missing fields, numeric strings,
invalid text or out-of-range values.

Input validation ensures that only acceptable data
enters the statistical processing pipeline.

### Validation Rules

| Input | Validity |
|---|---|
| 82 | Valid |
| 82.5 | Valid |
| "82" | Valid |
| "82.5" | Valid |
| 0 | Valid |
| 100 | Valid |
| -5 | Invalid |
| 105 | Invalid |
| "invalid" | Invalid |
| None | Invalid |
| True | Invalid |
| False | Invalid |
| NaN | Invalid |
| Positive infinity | Invalid |
| Negative infinity | Invalid |
| Missing score key | Invalid |

Valid scores must be between 0 and 100, inclusive.

Numeric strings are accepted because CSV files commonly
represent values as strings.

Invalid scores are represented using None.

---

## 5. Score Validation Function

```python
def parse_score(value: object) -> float | None:
    """Convert a raw value into a valid numerical score.

    Args:
        value: Raw score received from an input record.

    Returns:
        A float between 0 and 100, inclusive, or None
        if the value is invalid.

    Notes:
        Numeric strings are accepted.
        Booleans, NaN, infinity and out-of-range
        values are rejected.
    """
    if isinstance(value, bool):
        return None

    if not isinstance(value, (int, float, str)):
        return None

    try:
        score = float(value)
    except (ValueError, OverflowError):
        return None

    if not 0 <= score <= 100:
        return None

    return score
```

### Why use object as the input type?

Raw data can contain different Python object types.

The object annotation indicates that the function
may receive an arbitrary Python object.

The function explicitly checks the object's type
before attempting numerical conversion.

### Why reject Boolean values?

Python's bool type is a subclass of int.

```python
isinstance(True, int)
```

Output:

```text
True
```

Boolean values can also be converted into numbers.

```python
float(True)
float(False)
```

Results:

```text
1.0
0.0
```

Without explicit validation, Boolean values could
incorrectly be accepted as student scores.

### Why use isinstance()?

isinstance() checks whether an object belongs to
a specified type or one of its subclasses.

Example:

```python
isinstance(82, (int, float, str))
```

This returns True.

The processor accepts only integers, floats and
strings for numerical conversion, excluding Booleans.

### Why use try and except?

Converting an invalid numeric string raises ValueError.

```python
float("invalid")
```

Exception handling prevents one invalid record from
interrupting the entire processing operation.

OverflowError is also handled because converting
extremely large integers to floats may overflow.

### Why return None?

None represents an invalid or unavailable score.

Returning zero would be incorrect because zero is
a valid student score.

### Handling NaN and Infinity

The chained comparison:

```python
0 <= score <= 100
```

rejects values outside the permitted range.

NaN and positive or negative infinity also fail
this validation condition.

---

## 6. Defensive Programming

Defensive programming is an approach that anticipates
invalid inputs and unexpected conditions.

Its purpose is to improve software reliability and
prevent invalid data from propagating through a system.

Our processor applies defensive programming through:

- Explicit input type checking.
- Exception handling.
- Numerical range validation.
- Missing-key handling.
- Empty-input handling.
- Passing-threshold validation.

### Invalid Records vs Invalid Configuration

An invalid student score is treated as a data problem.

The record is skipped and counted.

An invalid passing threshold is treated as a
configuration problem.

The processor raises ValueError instead of silently
continuing.

```python
if (
    isinstance(min_score, bool)
    or not isinstance(min_score, (int, float))
    or not 0 <= min_score <= 100
):
    raise ValueError("Minimum score must be between 0 and 100.")
```

This distinction allows the application to handle
individual invalid records without hiding configuration
errors.

---

## 7. Dictionary Access

Python dictionaries support direct indexing and
the get() method.

### Direct Indexing

```python
row["score"]
```

Raises KeyError if the score key is missing.

### Using get()

```python
row.get("score")
```

Returns None by default if the score key is missing.

A custom default value can also be supplied.

```python
row.get("score", 0)
```

However, using zero as the default would be inappropriate
for this processor because missing scores must be skipped.

The processor therefore uses:

```python
row.get("score")
```

---

## 8. List Comprehensions and the Walrus Operator

The processor extracts valid scores using a list
comprehension.

```python
valid_scores = [score for row in rows if (score := parse_score(row.get("score"))) is not None]
```

### Execution Flow

1. Retrieve the next input record.
2. Extract its score using get().
3. Call parse_score().
4. Assign the result to score.
5. Check whether score is not None.
6. Append the valid score to the resulting list.

### Assignment Expression

The walrus operator := assigns a value to a variable
and produces that value within an expression.

It avoids calling the validation function twice.

Without the walrus operator, a possible implementation
would be:

```python
valid_scores = [
    parse_score(row.get("score")) for row in rows if parse_score(row.get("score")) is not None
]
```

This repeats the validation operation for valid records.

The assignment expression avoids this duplication.

### Why use is not None?

Zero is a valid score but evaluates to False in a
Boolean context.

```python
bool(0)
```

Output:

```text
False
```

Using a simple truth-value condition could incorrectly
exclude zero.

Checking is not None preserves all valid scores,
including 0.0.

### Equivalent Traditional Loop

```python
valid_scores = []

for row in rows:
    score = parse_score(row.get("score"))

    if score is not None:
        valid_scores.append(score)
```

Both implementations produce equivalent results
for the supported input contract.

The comprehension provides a concise representation.

---

## 9. Keyword-Only Parameters

Parameters appearing after * in a function signature
must be supplied using their names.

Example:

```python
def process_records(
    rows: list[dict[str, object]],
    *,
    min_score: float = 40.0,
) -> ProcessorReport:
```

Correct usage:

```python
process_records(rows, min_score=80)
```

Incorrect usage:

```python
process_records(rows, 80)
```

Keyword-only parameters improve readability and make
optional configuration values explicit.

The default threshold preserves the original behaviour
when no custom threshold is supplied.

---

## 10. Statistical Calculations

After validating the input records, the processor
calculates the required statistics.

### Valid Record Count

```python
count = len(valid_scores)
```

Returns the number of successfully validated scores.

### Average Score

```python
average = sum(valid_scores) / count if count else None
```

This conditional expression prevents division by zero.

Equivalent implementation:

```python
if count > 0:
    average = sum(valid_scores) / count
else:
    average = None
```

### Passed Record Count

```python
passed = sum(score >= min_score for score in valid_scores)
```

This uses a generator expression to evaluate the
passing condition for each valid score.

In Python, Boolean values behave numerically as:

```text
True  = 1
False = 0
```

For example:

```python
valid_scores = [82.0, 39.0, 40.0, 82.0]
min_score = 40.0
```

The comparisons produce:

```text
82 >= 40 -> True
39 >= 40 -> False
40 >= 40 -> True
82 >= 40 -> True
```

Therefore:

```text
passed = 1 + 0 + 1 + 1
passed = 3
```

The generator expression avoids constructing a
separate list of Boolean values.

### Failed Record Count

```python
failed = count - passed
```

Every valid score must either pass or fail.

Therefore, another iteration is unnecessary.

### Skipped Record Count

```python
skipped = len(rows) - count
```

The number of skipped records equals the total input
record count minus the valid record count.

### Return the Report

```python
return {
    "count": count,
    "avg": average,
    "passed": passed,
    "failed": failed,
    "skipped": skipped,
}
```

Returning the report allows other application
components to reuse the calculated results.

---

## 11. Invariants

An invariant is a condition that must remain true
for every supported result.

The processor maintains these invariants:

```python
passed + failed == count
```

```python
count + skipped == len(rows)
```

The first invariant ensures that all valid records
are classified as either passed or failed.

The second invariant ensures that every original
record is accounted for.

Additional expected conditions include:

```python
count >= 0
passed >= 0
failed >= 0
skipped >= 0
```

When count is zero, the average must be None.

Duplicate scores must still be counted because they
may represent different students.

---

## 12. Empty Input Handling

An empty dataset does not have a meaningful average.

Example:

```python
process_records([])
```

Expected result:

```python
{
    "count": 0,
    "avg": None,
    "passed": 0,
    "failed": 0,
    "skipped": 0,
}
```

Returning None distinguishes an unavailable average
from an actual average of zero.

This also prevents ZeroDivisionError.

A dataset containing only invalid records behaves
similarly, except that skipped equals the total
number of input records.

---

## 13. Separation of Concerns

Separation of concerns organizes software components
according to their responsibilities.

Our processor separates:

- Input validation.
- Statistical calculations.
- File operations.
- Command-line interaction.
- Testing.

The processor does not print results or perform
file operations internally.

Instead, it returns a dictionary that can be:

- Printed by another component.
- Serialized into JSON.
- Returned through an API.
- Stored in a database.
- Tested using assertions or pytest.

### Benefits

- Reusability.
- Maintainability.
- Independent testing.
- Reduced coupling.
- Easier integration.
- Improved debugging.

---

## 14. Professional Type Hints

Type hints describe the expected parameter and
return types of Python functions.

They improve:

- Readability.
- Maintainability.
- IDE assistance.
- Static analysis.
- Code review.
- Interface documentation.

Example:

```python
def parse_score(value: object) -> float | None:
```

This indicates that the function accepts an arbitrary
Python object and returns either a float or None.

### Generic Collections

```python
list[dict[str, object]]
```

This annotation represents a list of dictionaries
with string keys and values represented by object.

### Union Types

```python
float | None
```

This indicates that the value may be either
a float or None.

The | union syntax is supported from Python 3.10 onward.

### Runtime Enforcement

Python type hints are generally not enforced
automatically at runtime.

Example:

```python
def double(number: int) -> int:
    return number * 2
```

Python does not automatically reject:

```python
double("hello")
```

The result is:

```text
hellohello
```

Static type-checking tools can report this mismatch.

Runtime validation must be implemented separately.

---

## 15. TypedDict

TypedDict defines the expected structure of a
dictionary, including its keys and value types.

A generic dictionary annotation:

```python
-> dict
```

does not specify the expected dictionary fields.

TypedDict allows us to define those fields explicitly.

```python
from typing import TypedDict


class ProcessorReport(TypedDict):
    """Summary statistics for processed student records."""

    count: int
    avg: float | None
    passed: int
    failed: int
    skipped: int
```

The processor can then use:

```python
def process_records(
    rows: list[dict[str, object]],
    *,
    min_score: float = 40.0,
) -> ProcessorReport:
```

### Advantages of TypedDict

- Defines expected dictionary keys.
- Defines expected value types.
- Improves static type checking.
- Improves IDE autocomplete.
- Documents the output contract.
- Helps detect integration mistakes.

### TypedDict Limitations

TypedDict does not automatically validate dictionary
contents at runtime.

A TypedDict value is represented by a normal
dictionary at runtime.

Static type-checking tools such as mypy and Pyright
can identify incompatible dictionary structures.

### TypedDict vs Runtime Validation

TypedDict describes what a dictionary should contain.

Runtime validation checks what the dictionary
actually contains.

Both responsibilities are important when processing
untrusted data.

---

## 16. Professional Docstrings

A docstring is a string literal appearing as the first
statement of a module, class or function.

It documents the purpose and expected behaviour
of the component.

Professional public-function docstrings should
document relevant:

- Purpose.
- Parameters.
- Return values.
- Exceptions.
- Preconditions.
- Behavioural rules.

### Example

```python
def process_records(
    rows: list[dict[str, object]],
    *,
    min_score: float = 40.0,
) -> ProcessorReport:
    """Validate student records and calculate summary statistics.

    Args:
        rows: Student records containing raw score values.
        min_score: Inclusive passing threshold between 0 and 100.

    Returns:
        A report containing valid count, average, passed,
        failed and skipped record counts.

        The average is None when no valid scores exist.

    Raises:
        ValueError: If the passing threshold is invalid.

    Notes:
        Invalid records are skipped.
        The original input records are not modified.
    """
```

### Comments vs Docstrings

| Comments | Docstrings |
|---|---|
| Explain implementation details | Explain purpose and interface |
| Begin with # | Written as string literals |
| Generally intended for source-code readers | Available through introspection |
| Explain why a particular implementation exists | Document expected behaviour |

### Accessing Docstrings

Using help():

```python
help(process_records)
```

Using the __doc__ attribute:

```python
print(process_records.__doc__)
```

### Inspecting Documentation from the Terminal

```powershell
uv run --locked python -c "from src.processor import process_records; help(process_records)"
```

---

## 17. Complete Processor Implementation

File location:

```text
binit/projects/day-01/src/processor.py
```

```python
"""Validate student marks and generate statistical reports."""

from typing import TypedDict


class ProcessorReport(TypedDict):
    """Summary statistics for processed student records."""

    count: int
    avg: float | None
    passed: int
    failed: int
    skipped: int


def parse_score(value: object) -> float | None:
    """Convert a raw value into a valid numerical score.

    Args:
        value: Raw score received from an input record.

    Returns:
        A float between 0 and 100, inclusive, or None
        if the value is invalid.

    Notes:
        Numeric strings are accepted.
        Booleans, NaN, infinity and out-of-range
        values are rejected.
    """
    if isinstance(value, bool):
        return None

    if not isinstance(value, (int, float, str)):
        return None

    try:
        score = float(value)
    except (ValueError, OverflowError):
        return None

    if not 0 <= score <= 100:
        return None

    return score


def process_records(
    rows: list[dict[str, object]],
    *,
    min_score: float = 40.0,
) -> ProcessorReport:
    """Validate student records and calculate summary statistics.

    Args:
        rows: Student records containing raw score values.
        min_score: Inclusive passing threshold between 0 and 100.

    Returns:
        A report containing valid count, average, passed,
        failed and skipped record counts.

        The average is None when no valid scores exist.

    Raises:
        ValueError: If the passing threshold is invalid.

    Notes:
        Invalid records are skipped.
        The original input records are not modified.
    """
    if (
        isinstance(min_score, bool)
        or not isinstance(min_score, (int, float))
        or not 0 <= min_score <= 100
    ):
        raise ValueError("Minimum score must be between 0 and 100.")

    valid_scores = [score for row in rows if (score := parse_score(row.get("score"))) is not None]

    count = len(valid_scores)
    average = sum(valid_scores) / count if count else None
    passed = sum(score >= min_score for score in valid_scores)
    failed = count - passed
    skipped = len(rows) - count

    return {
        "count": count,
        "avg": average,
        "passed": passed,
        "failed": failed,
        "skipped": skipped,
    }
```

---

## 18. Behaviour Verification

The processor is initially verified using assertions
inside main.py.

These assertions will later be complemented by a
comprehensive automated pytest suite.

File location:

```text
binit/projects/day-01/main.py
```

```python
from src.processor import process_records

rows = [
    {"name": "Aman", "score": 82},
    {"name": "Riya", "score": 39},
    {"name": "Neha", "score": "40"},
    {"name": "Kabir", "score": 82},
    {"name": "Dev", "score": -5},
    {"name": "Sam", "score": "invalid"},
    {"name": "Priya"},
]

report = process_records(rows)

print(report)

assert report == {
    "count": 4,
    "avg": 60.75,
    "passed": 3,
    "failed": 1,
    "skipped": 3,
}

assert process_records([]) == {
    "count": 0,
    "avg": None,
    "passed": 0,
    "failed": 0,
    "skipped": 0,
}

assert process_records(rows, min_score=80)["passed"] == 2
assert process_records([{"score": 0}])["count"] == 1
assert process_records([{"score": True}])["skipped"] == 1

assert report["passed"] + report["failed"] == report["count"]
assert report["count"] + report["skipped"] == len(rows)

print("All assertions passed.")
```

### Execution Command

```powershell
uv run --locked python main.py
```

### Verified Output Before Type-Hint Refactoring

```text
{'count': 4, 'avg': 60.75, 'passed': 3, 'failed': 1, 'skipped': 3}
All assertions passed.
```

### Execution Trace

| Operation | Result |
|---|---|
| Total input records | 7 |
| Valid scores | [82.0, 39.0, 40.0, 82.0] |
| Sum of valid scores | 243.0 |
| Valid record count | 4 |
| Average | 60.75 |
| Passed | 3 |
| Failed | 1 |
| Skipped | 3 |

### Important Verification Principle

Passing these assertions verifies the selected
test cases.

It does not prove correctness for every possible
input.

Additional edge cases will be covered using pytest.

---

## 19. Debugging Experience — AssertionError

### Situation

While implementing the marks processor, the program
returned None instead of the expected report.

### Actual Error

```text
None

Traceback (most recent call last):
    assert report == {
AssertionError
```

### Root Cause

The valid_scores comprehension was incorrectly
indented inside the threshold-validation if block.

It was also placed after the raise statement.

The statistical calculations and return statement
were missing.

### Incorrect Implementation

```python
if (
    isinstance(min_score, bool)
    or not isinstance(min_score, (int, float))
    or not 0 <= min_score <= 100
):
    raise ValueError("Minimum score must be between 0 and 100.")

    valid_scores = [score for row in rows if (score := parse_score(row.get("score"))) is not None]
```

### Why It Failed

If the threshold was invalid, raise immediately
interrupted the normal execution of the function.

Therefore, the code following raise could not execute.

If the threshold was valid, Python skipped the
entire if block.

Therefore, the comprehension never executed in
either situation.

The function reached its end without returning
a value, so Python implicitly returned None.

The assertion failed because None was not equal
to the expected dictionary.

### Unreachable Code

Unreachable code is source code that cannot execute
along the relevant program execution paths.

Example:

```python
def example():
    return 10

    print("Unreachable")
```

The print statement cannot execute because the
function has already returned.

### Resolution

The following changes were made:

1. Move valid_scores outside the conditional block.
2. Complete the statistical calculations.
3. Explicitly return the report dictionary.
4. Rerun the existing assertions.
5. Run Ruff linting and formatting checks.

### Result

The processor successfully returned the expected
report.

All preliminary assertions passed.

Ruff linting and formatting checks also passed.

### Lessons Learned

- Python indentation determines block structure.
- raise interrupts normal execution.
- Code after an unconditional raise is unreachable.
- Functions without explicit return values return None.
- Assertion failures should be investigated by comparing
  actual and expected outputs.
- Correct tests should not be changed merely to hide
  implementation errors.

---

## 20. Time and Space Complexity

Let n represent the number of input records.

Let k represent the number of valid records.

Since every valid record originates from the input:

```text
k <= n
```

### Time Complexity

Score validation iterates through n records.

Calculating the average iterates through k valid scores.

Calculating the passing count also iterates through
k valid scores.

Therefore:

```text
O(n + k + k)
```

Since k cannot exceed n:

```text
O(n)
```

This assumes bounded-size input values and constant-cost
score conversion.

### Space Complexity

The valid_scores list stores up to n scores.

Therefore:

```text
O(n)
```

The generator expression used for counting passed
records does not construct an additional list.

### Possible Optimization

A single-pass implementation could maintain:

- Valid count.
- Running total.
- Passed count.
- Failed count.
- Skipped count.

This would avoid storing every valid score.

Its additional space complexity would be O(1),
assuming fixed-size numerical values and counters.

The current implementation prioritizes readability
and practical comprehension usage.

---

## 21. Code Quality Verification

Run the following commands from the Day 1 project
directory.

### Format Source Code

```powershell
uv run --locked ruff format .
```

### Run Lint Checks

```powershell
uv run --locked ruff check .
```

### Verify Formatting

```powershell
uv run --locked ruff format --check .
```

### Verify Application Behaviour

```powershell
uv run --locked python main.py
```

Passing linting and formatting checks does not
guarantee logical correctness.

Behaviour verification must also be performed.

After updating type hints and docstrings, rerun
these commands to confirm that the existing
behaviour remains unchanged.

---

## 22. AI Engineering Applications

The same processing architecture can be used for
multiple AI engineering tasks.

### Model Evaluation

- Validate model accuracy scores.
- Reject invalid evaluation results.
- Calculate average accuracy.
- Count models meeting deployment thresholds.

### Inference Monitoring

- Validate inference latency.
- Calculate average response time.
- Identify slow requests.
- Count invalid monitoring records.

### Data Cleaning

- Validate dataset fields.
- Reject malformed values.
- Normalize numerical data.
- Generate data-quality reports.

### RAG Applications

- Validate retrieval scores.
- Filter invalid search results.
- Calculate retrieval statistics.
- Generate evaluation summaries.

### Agent Applications

- Validate tool responses.
- Process execution records.
- Summarize successful and failed operations.
- Generate structured execution reports.

The underlying engineering principles remain the same:

- Validate inputs.
- Separate responsibilities.
- Define clear interfaces.
- Return structured results.
- Test expected behaviour.
- Document public functions.

---

# Interview Questions and Answers

## Q1. What is an interface contract?

An interface contract defines the expected inputs,
outputs and behaviour of a software component.

It allows developers to integrate components
without depending on internal implementation details.

## Q2. What is defensive programming?

Defensive programming anticipates invalid inputs
and unexpected conditions to improve reliability.

Examples include input validation, exception handling
and boundary-condition checks.

## Q3. Why separate validation from processing?

Separating validation reduces duplicated logic,
improves reusability and allows each responsibility
to be tested independently.

## Q4. What is the difference between dict.get()
and direct dictionary indexing?

Direct indexing raises KeyError when a key is missing.

The get() method returns a default value, which is
None unless another default is specified.

## Q5. Why use object as the input type of parse_score()?

Raw input can contain different Python object types.

Using object describes this broad input contract
while explicit runtime checks determine which
values are acceptable.

## Q6. Why explicitly reject Boolean scores?

Python's bool type is a subclass of int.

Without explicit validation, True and False could
incorrectly be accepted as numerical scores.

## Q7. What is isinstance()?

isinstance() checks whether an object is an instance
of a specified type or one of its subclasses.

It also supports checking against a tuple of types.

## Q8. What is the walrus operator?

The := operator is an assignment expression.

It assigns a value to a variable and produces that
value within an expression.

## Q9. Why use the walrus operator in this processor?

It allows the validation result to be stored and
reused inside a comprehension.

This avoids repeated validation calls.

## Q10. Why use is not None instead of a truth-value check?

A valid score of zero evaluates to False.

Checking is not None retains zero while rejecting
the sentinel used to represent invalid scores.

## Q11. What are keyword-only parameters?

Keyword-only parameters must be supplied using their
parameter names rather than as positional arguments.

They improve readability and make configuration
values explicit.

## Q12. Why return None for an empty dataset average?

Zero represents an actual numerical value.

None represents the absence of a meaningful average.

This also avoids division by zero.

## Q13. How does sum() count Boolean conditions?

Python Boolean values behave numerically as
True = 1 and False = 0.

A generator expression can produce Boolean results,
which sum() adds together to count true conditions.

## Q14. What is an invariant?

An invariant is a condition that must remain true
for every supported result or operation.

For this processor:

passed + failed == count

count + skipped == len(rows)

## Q15. Why return a dictionary instead of printing
inside a processing function?

Returning a dictionary allows other components
to reuse, test, transform or serialize the result.

Printing primarily displays information and introduces
a presentation-related side effect.

## Q16. What is separation of concerns?

Separation of concerns divides software components
according to their responsibilities.

For example, validation, processing, file operations
and command-line interaction can be implemented
independently.

## Q17. What is the time complexity of this processor?

O(n), assuming bounded-size input values.

The processor performs a constant number of
linear passes through the records or valid scores.

## Q18. What is the additional space complexity?

O(n), because the processor stores valid scores
in a separate list.

## Q19. Can the processor use O(1) additional space?

Yes.

A single-pass implementation could maintain
running totals and counters instead of storing
all valid scores.

## Q20. Are Python type hints enforced at runtime?

No. Python type hints primarily support developers,
IDEs and static type-checking tools.

Runtime validation must be implemented separately.

## Q21. What is TypedDict?

TypedDict defines the expected keys and value
types of a dictionary.

It provides structural typing information for
static analysis.

## Q22. What is the difference between dict and TypedDict?

dict is a general-purpose dictionary type.

TypedDict describes a dictionary with a specific
expected structure.

## Q23. Does TypedDict perform runtime validation?

No.

TypedDict provides static typing information.

A TypedDict value behaves as a normal dictionary
at runtime.

## Q24. What does float | None mean?

It is a union type annotation.

The annotated value may be either a floating-point
number or None.

## Q25. What is a docstring?

A docstring is a string literal appearing as the
first statement of a module, class or function.

It documents the purpose and expected behaviour
of the component.

## Q26. What is the difference between comments
and docstrings?

Comments generally explain implementation details.

Docstrings document the public interface, purpose
and expected behaviour of a component.

## Q27. How can we access a function's docstring?

Using help(function) or function.__doc__.

## Q28. What is unreachable code?

Unreachable code is code that cannot execute
along the relevant program execution paths.

For example, code immediately after an unconditional
return or raise in the same block is unreachable.

## Q29. What happens when a Python function has
no explicit return statement?

Python implicitly returns None when execution
reaches the end of the function.

## Q30. What is an AssertionError?

AssertionError is raised when an executed assert
statement evaluates to False.

Assertions can verify expected behaviour during
development and testing.

## Q31. What is the difference between ValueError
and TypeError?

ValueError indicates that an operation received
a value of an acceptable type but an inappropriate
value.

TypeError indicates that an operation received
an incompatible type or was applied incorrectly.

## Q32. Why raise an exception for an invalid threshold
but skip invalid student records?

Invalid records are individual data-quality problems.

An invalid threshold is a configuration problem
that affects the interpretation of every record.

Raising an exception prevents the application from
silently producing misleading results.

## Q33. Why are type hints important in AI Engineering?

AI applications exchange structured information
between APIs, model providers, retrieval components
and evaluation pipelines.

Precise type hints make these interfaces clearer
and help identify integration mistakes during
development.

## Q34. Does passing Ruff checks guarantee correctness?

No.

Linting and formatting checks do not verify
the complete business behaviour of an application.

Automated tests are required.

## Q35. How would you explain this project in an interview?

I developed a reusable Python data-processing module
that validates raw student records and generates
structured statistical reports.

I separated input validation from business logic,
handled invalid values and empty datasets, implemented
configurable passing thresholds and documented the
interface using TypedDict and professional docstrings.

I verified the implementation using assertions and
Ruff quality checks.

The design can be extended to process AI model
evaluation records, inference metrics and other
structured datasets.

---

## Official References

- Python Documentation:
  https://docs.python.org/3/

- Python Typing:
  https://docs.python.org/3/library/typing.html

- Python Built-in Functions:
  https://docs.python.org/3/library/functions.html

- PEP 572 — Assignment Expressions:
  https://peps.python.org/pep-0572/

- PEP 589 — TypedDict:
  https://peps.python.org/pep-0589/

- PEP 257 — Docstring Conventions:
  https://peps.python.org/pep-0257/

- uv Documentation:
  https://docs.astral.sh/uv/

- Ruff Documentation:
  https://docs.astral.sh/ruff/