# Conditional Statements in Python

Conditional statements let a program choose which instructions to run based on whether a condition is true or false. Python uses `if`, `elif`, and `else` for branching.

## The `if` statement

The condition is evaluated first. If it is true, Python runs the indented block:

```python
temperature = 28

if temperature > 25:
    print("It is warm.")
```

The colon (`:`) starts the block. Indentation defines the block; use consistent indentation (commonly four spaces).

## `if`, `elif`, and `else`

Use `elif` for additional conditions and `else` for the case where none of the preceding conditions matched. Python runs at most one branch in an `if`/`elif`/`else` chain.

```python
score = 83

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "Needs improvement"

print(grade)
```

The order matters: once a condition is true, later branches are skipped. This example assumes `score` is in the range 0 to 100.

## Conditions and combining them

Conditions commonly use comparison operators:

```python
age >= 18
password == entered_password
0 <= score <= 100
```

Combine conditions with `and`, `or`, and `not`:

```python
if age >= 18 and has_permission:
    print("Access allowed")

if is_weekend or is_holiday:
    print("No classes today")
```

Use parentheses to make complex conditions easier to read:

```python
if (age >= 18 and has_permission) or is_admin:
    print("Access allowed")
```

Python evaluates `and` and `or` from left to right and short-circuits when the result is already determined.

## Truth values

An `if` condition can be any expression whose result Python can test for truth. Common falsey values include `False`, `None`, numeric zero, and empty strings or collections. Most other values are truthy.

```python
name = input("Name (leave blank to skip): ")

if name:
    print(f"Hello, {name}!")
else:
    print("No name was entered.")
```

Use an explicit comparison when it makes your intent clearer, for example `if count == 0:`.

## Nested conditions

An `if` statement can appear inside another branch. Use nesting when the second check only matters after the first check succeeds:

```python
if account_is_active:
    if password_is_correct:
        print("Sign in successful")
    else:
        print("Incorrect password")
else:
    print("Account is inactive")
```

For simpler cases, combining conditions with `and` can avoid unnecessary nesting.

## Conditional expression

For a simple choice that produces one value, Python has a conditional expression:

```python
status = "adult" if age >= 18 else "minor"
```

For multiple branches or longer expressions, a regular `if`/`elif`/`else` statement is usually easier to read.

## Example: classify a number

```mermaid
flowchart TD
    A([Start]) --> B[/Input a number/]
    B --> C{Is number > 0?}
    C -- Yes --> D[Display "Positive"]
    C -- No --> E{Is number < 0?}
    E -- Yes --> F[Display "Negative"]
    E -- No --> G[Display "Zero"]
    D --> H([End])
    F --> H
    G --> H
```

Equivalent Python code:

```python
number = float(input("Enter a number: "))

if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")
```

## Common mistakes

- Use `==` to compare values; `=` is assignment.
- Include the colon after `if`, `elif`, and `else`.
- Indent the statements that belong to each branch.
- Use `elif` when branches are mutually exclusive. Separate `if` statements are all checked independently.
- Do not use `is` for ordinary value comparisons; reserve it for identity checks such as `value is None`.

## Quick checklist

1. Make each condition clear and testable.
2. Order `elif` branches from the most specific to the most general when needed.
3. Ensure every branch is indented consistently.
4. Test boundary values, such as exactly 0 or exactly a threshold.
