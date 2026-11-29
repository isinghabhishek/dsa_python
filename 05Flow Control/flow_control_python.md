# Flow Control in Python

**Flow control** determines the order in which a program's instructions run. Python programs use sequence (one statement after another), selection (`if` statements), and iteration (loops). This guide focuses on loops and statements that change loop execution.

## `for` loops

A `for` loop visits items from an iterable, such as a list, string, or `range`:

```python
for fruit in ["apple", "pear", "plum"]:
    print(fruit)
```

Use `range()` when you need a sequence of integers:

| Form | Values produced |
| --- | --- |
| `range(stop)` | `0` through `stop - 1` |
| `range(start, stop)` | `start` through `stop - 1` |
| `range(start, stop, step)` | Steps by `step`, stopping before `stop` |

The stop value is excluded. The step cannot be zero.

```python
for number in range(1, 6):
    print(number)  # 1, 2, 3, 4, 5
```

When looping over a collection, iterate over its values directly unless you specifically need indexes.

## `while` loops

A `while` loop repeats as long as its condition is true. The condition is checked before each iteration, so the body may run zero times.

```python
count = 1

while count <= 3:
    print(count)
    count += 1
```

Update the state used by the condition so the loop can eventually finish. If the condition never becomes false and the loop is not exited with `break`, the program can get stuck in an infinite loop.

## `break`, `continue`, and `pass`

- `break` exits the nearest enclosing loop immediately.
- `continue` skips the rest of the current iteration and proceeds to the next one.
- `pass` does nothing; it can temporarily fill a block that must contain a statement.

```python
for number in range(1, 6):
    if number == 2:
        continue
    if number == 5:
        break
    print(number)
```

This prints `1`, `3`, and `4`: the iteration for 2 is skipped, and the loop ends when it reaches 5.

## Loop `else`

A loop may have an `else` block. It runs if the loop finishes normally, but not if the loop exits with `break`. This is useful for searches:

```python
numbers = [4, 8, 12]
target = 8

for number in numbers:
    if number == target:
        print("Found")
        break
else:
    print("Not found")
```

The `else` belongs to the `for` loop, not to the `if` statement. If the target is not found, the loop finishes without `break` and prints `"Not found"`.

## Nested loops

A loop inside another loop is a **nested loop**. For every outer iteration, the inner loop runs to completion unless control flow exits it.

```python
for row in range(1, 4):
    for column in range(1, 3):
        print(row, column)
```

The outer loop can represent rows and the inner loop can represent items within each row. With `r` outer iterations and `c` inner iterations, the inner body runs `r * c` times.

## Example: add numbers from 1 through `n`

```mermaid
flowchart TD
    A([Start]) --> B[Set total = 0 and number = 1]
    B --> C{Is number <= n?}
    C -- Yes --> D[Add number to total]
    D --> E[Increase number by 1]
    E --> C
    C -- No --> F[/Display total/]
    F --> G([End])
```

Equivalent Python code:

```python
n = 5
total = 0

for number in range(1, n + 1):
    total += number

print(total)  # 15
```

`range(1, n + 1)` includes `n` because the stop value of `range` is excluded.

## Choosing a loop

- Use `for` when iterating over a collection or a known sequence of values.
- Use `while` when repetition depends on a condition that may change as the program runs.
- Use `break` only when the loop should end early; use a clear loop condition when possible.
- Keep loop bodies focused, and check that every `while` loop has a way to make progress or exit.
