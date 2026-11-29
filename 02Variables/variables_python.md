# Variables in Python

A **variable** is a name that refers to a value in a Python program. Assign a value with `=`:

```python
score = 85
```

Here, `score` refers to the integer value `85`. Python does not require a separate declaration before assignment. A name is available after it has been assigned.

## Assignment and types

Python is dynamically typed: you do not declare a variable's type in advance, and the same name can later refer to a value of another type.

```python
result = 42
result = "complete"
```

The value has a type; the variable name is not permanently restricted to one type. Use `type(value)` when you need to inspect a value's type.

| Example value | Common type | Example |
| --- | --- | --- |
| Whole number | `int` | `count = 3` |
| Decimal number | `float` | `temperature = 21.5` |
| Text | `str` | `name = "Asha"` |
| True or false | `bool` | `is_ready = True` |
| No value | `NoneType` | `result = None` |

`None` is commonly used to represent the absence of a value. `True`, `False`, and `None` are case-sensitive Python values.

## Naming variables

- Start a name with a letter or underscore; later characters can also include digits.
- Names are case-sensitive: `score`, `Score`, and `SCORE` are different names.
- Do not use Python keywords such as `if`, `for`, or `class` as variable names.
- Prefer descriptive `snake_case` names, such as `total_price` or `student_name`.
- Uppercase names such as `MAX_RETRIES` are conventionally used for constants, but Python does not enforce constants.

## Common assignment patterns

```python
width = 4                 # Assign one value
height = 6
area = width * height     # Use assigned values in an expression

x, y = 10, 20              # Assign multiple names at once
counter = 0
counter += 1               # Update an existing variable
```

The assignment operator `=` stores a value under a name. It is different from `==`, which compares two values for equality.

## Getting input into variables

`input()` returns text (`str`), even when the user types digits. Convert the text when the program needs a number:

```python
quantity = int(input("Quantity: "))
unit_price = float(input("Unit price: "))
total = quantity * unit_price

print(f"Total: {total}")
```

If the text cannot be converted to the requested number type, Python raises a `ValueError`.

## Example: calculate a purchase total

```mermaid
flowchart TD
    A([Start]) --> B[/Input quantity and unit price/]
    B --> C[Assign quantity and unit_price]
    C --> D[Calculate total = quantity * unit_price]
    D --> E[/Display total/]
    E --> F([End])
```

The diagram's input values become variables in the code. `total` is assigned the result of an expression that uses the other two variables.

## Quick checklist

1. Choose a clear name that describes the value.
2. Assign a value before using the name.
3. Use a suitable type, converting input text when necessary.
4. Remember that `=` assigns and `==` compares.
5. Keep names consistent and follow `snake_case` for ordinary variables.
