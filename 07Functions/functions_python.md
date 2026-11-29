# Functions in Python

A **function** is a named, reusable block of code. Functions help divide a program into smaller parts, avoid repeating logic, and make code easier to test.

## Define and call a function

Use `def` to define a function. The body is indented and runs when the function is called:

```python
def greet(name):
    """Return a greeting for name."""
    return f"Hello, {name}!"


message = greet("Mina")
print(message)
```

`name` is a **parameter** in the definition. `"Mina"` is an **argument** passed in the call. A function definition does not run its body by itself.

## Parameters and arguments

Python supports positional arguments, keyword arguments, and default parameter values:

```python
def describe_pet(name, animal="dog"):
    print(f"{name} is a {animal}.")


describe_pet("Ravi")                 # Uses the default animal
describe_pet("Mina", "cat")          # Positional arguments
describe_pet(name="Omar", animal="fish")  # Keyword arguments
```

Required parameters must be supplied. Parameters with defaults can be omitted. In a function definition, parameters without defaults must come before parameters with defaults.

## Return values and `print()`

`return` sends a result back to the caller and ends the function. `print()` displays text but does not return that text as the function's result.

```python
def multiply(first, second):
    return first * second


product = multiply(4, 3)
print(product)  # 12
```

If execution reaches the end of a function without a `return` statement, the function returns `None`. A function can return multiple values, which Python packs into a tuple:

```python
def min_and_max(values):
    return min(values), max(values)


smallest, largest = min_and_max([4, 1, 9])
```

## Scope and local variables

A variable assigned inside a function is local to that function unless declared otherwise. Parameters are local names too:

```python
def calculate_area(width, height):
    area = width * height
    return area
```

Here, `width`, `height`, and `area` are local to `calculate_area`. Prefer passing values through parameters and returning results rather than changing global variables; this makes a function's inputs and outputs easier to understand.

## Docstrings and type hints

A docstring is a string at the start of a function body that describes its purpose. Type hints document the expected types; Python does not enforce them automatically at runtime.

```python
def rectangle_area(width: float, height: float) -> float:
    """Return the area of a rectangle."""
    return width * height
```

Choose names that describe what the function does, usually in `snake_case`, and keep each function focused on one task.

## Mutable default argument caution

Default values are created when the function is defined. Avoid using a mutable object such as a list as a default when each call should get its own list:

```python
def add_item(item, items=None):
    if items is None:
        items = []
    items.append(item)
    return items
```

Using `None` this way creates a new list for each call that does not provide `items`.

## Recursion

A recursive function calls itself. It needs a **base case** that stops the recursion and a step that makes progress toward that case:

```python
def factorial(number):
    if number < 0:
        raise ValueError("number must be non-negative")
    if number <= 1:
        return 1
    return number * factorial(number - 1)
```

The base case is `number <= 1`; each recursive call uses a smaller number. Recursion is useful for some problems, but very deep recursion can exceed Python's recursion limit.

## Example: convert minutes to hours and minutes

```mermaid
flowchart TD
    A([Start]) --> B[/Input total minutes/]
    B --> C[Call split_minutes]
    C --> D[Return hours and remaining minutes]
    D --> E[/Display result/]
    E --> F([End])
```

Equivalent Python code:

```python
def split_minutes(total_minutes):
    hours = total_minutes // 60
    remaining_minutes = total_minutes % 60
    return hours, remaining_minutes


minutes = int(input("Total minutes: "))
hours, remaining = split_minutes(minutes)
print(f"{hours} hour(s) and {remaining} minute(s)")
```

The function receives one value, calculates two results, and returns them for the caller to use.

## Common mistakes

- Define the function before calling it.
- Include parentheses when calling it: `greet("Mina")`, not just `greet`.
- Use `return` when the caller needs a result; `print()` alone only displays it.
- Pass the required arguments, and check their order when using positional arguments.
- Ensure every recursive call moves toward a base case.

## Quick checklist

1. Give the function a clear name and focused purpose.
2. List the inputs as parameters.
3. Return a result when the caller needs one.
4. Use local variables and avoid unnecessary global state.
5. Test normal inputs and important edge cases.
