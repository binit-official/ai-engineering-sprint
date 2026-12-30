# Day 1 — Decorators and Generators

## 1. Decorators

A decorator is a callable that accepts a function
and typically returns a wrapped function to extend
its behaviour without directly modifying its
implementation.

```python
@decorator
def function():
    pass
```

This is equivalent to applying the decorator
to the function and assigning the result back
to its name.

## 2. First-Class Functions and Closures

Python functions can be assigned to variables,
passed as arguments and returned from functions.

A closure allows an inner function to retain
access to its enclosing function's variables.

Decorators commonly use closures to retain
references to original functions.

## 3. Variable Arguments

- *args collects positional arguments into a tuple.
- **kwargs collects keyword arguments into a dictionary.

These allow wrappers to forward arguments to
functions with different signatures.

## 4. functools.wraps

functools.wraps preserves important metadata
from the original function, including:

- Function name.
- Docstring.
- Type annotations.
- Module information.

It also provides the __wrapped__ attribute.

## 5. Execution Timing

time.perf_counter() provides a high-resolution
monotonic counter suitable for elapsed-time
measurement.

Elapsed milliseconds:

(end - start) * 1000

The timer decorator uses try/finally to display
execution duration during both normal returns
and exception propagation.

The original function's result is preserved.

ParamSpec represents the original parameter types.

TypeVar represents the original return type.

Implementation: src/decorators.py

## 6. Generators

A generator is an iterator that produces values
lazily instead of materializing all results.

A generator function contains yield.

When yield executes, the function produces a
value and suspends execution while retaining
its state.

The next() function resumes iteration.

Once exhausted, next() raises StopIteration.

## 7. Generator Expressions

A generator expression produces values lazily.

```python
squares = (number**2 for number in range(10))
```

Unlike a list comprehension, it does not
immediately construct a complete result collection.

Generator objects are generally single-use.

## 8. yield from

yield from delegates iteration to another
iterable.

```python
def generate_numbers():
    yield from range(5)
```

This simplifies code that yields elements
from existing iterables.

## 9. Streaming File Processing

```python
def read_lines(path):
    with open(path, encoding="utf-8") as file:
        yield from file
```

The implementation produces individual file
lines without loading the entire file into memory.

Memory consumption depends primarily on line
size and buffering rather than the total
number of lines.

The file remains open during suspended iteration.

It closes when the generator finishes or is
explicitly closed.

Implementation: src/generators.py

## 10. Time and Space Complexity

Processing n lines requires O(n) iteration time,
assuming bounded line lengths.

Streaming requires O(1) auxiliary space relative
to the number of lines under the same assumption.

Materializing all generated values into a list
would require O(n) additional space.

## 11. AI Engineering Applications

Decorators:

- Inference timing.
- Logging and monitoring.
- Retry mechanisms.
- Authentication.
- Agent instrumentation.

Generators:

- Large dataset ingestion.
- Document processing.
- Batch inference pipelines.
- Streaming model responses.
- Log processing.
- Memory-efficient transformations.

The current marks processor and CLI still
materialize their input records.

The streaming generator is an independent
utility and does not automatically make the
entire application memory-efficient.

---

# Interview Questions and Answers

## Q1. What is a decorator?

A callable that accepts another function and
typically returns a wrapped function to extend
its behaviour.

## Q2. What is a closure?

An inner function that retains access to
variables from its enclosing scope.

## Q3. Why use functools.wraps?

It preserves important metadata from the
original decorated function.

## Q4. Why use perf_counter() for timing?

It provides a high-resolution monotonic counter
suitable for measuring elapsed durations.

## Q5. Why use finally in a timing decorator?

It ensures that timing logic executes during
normal returns and exception propagation.

## Q6. What is a generator?

A lazy iterator that produces values one
at a time and retains execution state.

## Q7. What is the difference between yield and return?

yield produces a value and suspends execution.

return terminates the function.

## Q8. What is lazy evaluation?

Producing a value only when it is requested,
rather than calculating all values in advance.

## Q9. What is the difference between a generator
expression and a list comprehension?

A list comprehension constructs a complete list.

A generator expression produces values lazily.

## Q10. What is StopIteration?

An exception indicating that an iterator
has no more values to produce.

## Q11. Can an exhausted generator be reused?

No. A new generator must normally be created
to repeat the iteration.

## Q12. What does yield from do?

It delegates iteration to another iterable
or generator.

## Q13. Why use generators for large files?

They allow records to be processed incrementally
without storing the entire file in memory.

## Q14. Does using a generator always guarantee
constant memory usage?

No. Memory usage depends on the generator's
internal state, element sizes and whether
the consumer accumulates results.

## Q15. What is the difference between an iterable
and an iterator?

An iterable can provide an iterator through iter().

An iterator produces values through next() and
maintains iteration state.

Every generator is an iterator.

Not every iterator is a generator.