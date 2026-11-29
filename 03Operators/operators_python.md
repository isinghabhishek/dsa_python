# Operators in Python

An **operator** performs an operation on one or more values. The values it acts on are called **operands**. For example, in `total = price * quantity`, `*` is the operator and `price` and `quantity` are operands.

## Arithmetic operators

| Operator | Meaning | Example |
| --- | --- | --- |
| `+` | Addition | `7 + 3` gives `10` |
| `-` | Subtraction | `7 - 3` gives `4` |
| `*` | Multiplication | `7 * 3` gives `21` |
| `/` | Division | `7 / 2` gives `3.5` |
| `//` | Floor division | `7 // 2` gives `3` |
| `%` | Remainder (modulo) | `7 % 2` gives `1` |
| `**` | Exponentiation | `7 ** 2` gives `49` |

`//` rounds the quotient down to the next integer value; with negative numbers, this means toward negative infinity (`-7 // 2` gives `-4`). `/` produces a floating-point result, including when both operands are integers.

## Comparison operators

Comparisons produce `True` or `False`:

| Operator | Meaning |
| --- | --- |
| `==` | Equal to |
| `!=` | Not equal to |
| `<` | Less than |
| `<=` | Less than or equal to |
| `>` | Greater than |
| `>=` | Greater than or equal to |

Comparisons can be chained. For example, `0 <= score <= 100` checks that `score` is in the inclusive range from 0 to 100. `=` assigns a value; `==` compares values.

## Logical operators

| Operator | Meaning | Example |
| --- | --- | --- |
| `and` | True when both conditions are true | `age >= 18 and has_id` |
| `or` | True when at least one condition is true | `is_weekend or is_holiday` |
| `not` | Reverses a truth value | `not is_closed` |

`and` and `or` short-circuit: Python may skip evaluating the right-hand operand when the left-hand operand already determines the result. They return one of their operands, not necessarily a `bool`; in an `if` condition, the result is tested for truth.

## Assignment operators

The basic assignment operator is `=`. Augmented assignment operators combine an operation with reassignment:

| Operator | Similar to |
| --- | --- |
| `+=` | `x = x + value` |
| `-=` | `x = x - value` |
| `*=` | `x = x * value` |
| `/=` | `x = x / value` |
| `//=` | `x = x // value` |
| `%=` | `x = x % value` |
| `**=` | `x = x ** value` |

For example, `count += 1` increases `count` by one. Python does not have `++` or `--` increment/decrement operators.

## Membership and identity operators

- `in` and `not in` check whether a value is present in a collection. For a dictionary, membership checks its keys.
- `is` and `is not` check whether two names refer to the same object. Use `==` to compare values for equality. A common identity check is `result is None`.

```python
print("py" in "python")       # True
print("name" in {"name": 1})  # True: dictionary keys are checked

result = None
print(result is None)         # True
```

## Bitwise operators

Bitwise operators work on the binary digits of integers. They are often used in low-level or specialized code.

| Operator | Meaning | Example |
| --- | --- | --- |
| `&` | Bitwise AND | `5 & 3` gives `1` |
| `|` | Bitwise OR | `5 | 3` gives `7` |
| `^` | Bitwise XOR | `5 ^ 3` gives `6` |
| `~` | Bitwise inversion | `~5` gives `-6` |
| `<<` | Left shift | `5 << 1` gives `10` |
| `>>` | Right shift | `5 >> 1` gives `2` |

Do not confuse bitwise `&` and `|` with logical `and` and `or`. Use the logical operators for conditions.

## Operator precedence

When an expression contains multiple operators, Python follows precedence rules. The following lists common operators from higher to lower precedence:

| Order | Operators |
| --- | --- |
| 1 (highest) | Parentheses: `(expression)` |
| 2 | Exponentiation: `**` |
| 3 | Unary plus, unary minus, inversion: `+x`, `-x`, `~x` |
| 4 | Multiplication, division, floor division, remainder: `*`, `/`, `//`, `%` |
| 5 | Addition and subtraction: `+`, `-` |
| 6 | Shifts: `<<`, `>>` |
| 7-9 | Bitwise AND `&`, XOR `^`, then OR `|` |
| 10 | Comparisons, membership, and identity: `<`, `==`, `in`, `is`, and related operators |
| 11 | Logical NOT: `not` |
| 12 | Logical AND: `and` |
| 13 (lowest here) | Logical OR: `or` |

Use parentheses when they make the intended order clearer:

```python
result = (2 + 3) * 4  # 20
```

Exponentiation groups from right to left, so `2 ** 3 ** 2` means `2 ** (3 ** 2)`. Also, `-2 ** 2` means `-(2 ** 2)`, which is `-4`; write `(-2) ** 2` to get `4`.

## Example: apply a conditional discount

This example applies a 10% discount when the subtotal is at least 100 and at least two items are purchased.

```mermaid
flowchart TD
    A([Start]) --> B[/Input unit price and quantity/]
    B --> C[Calculate subtotal = unit_price * quantity]
    C --> D{subtotal >= 100 and quantity >= 2?}
    D -- Yes --> E[Calculate total = subtotal * 0.9]
    D -- No --> F[Set total = subtotal]
    E --> G[/Display total/]
    F --> G
    G --> H([End])
```

Equivalent Python code:

```python
unit_price = float(input("Unit price: "))
quantity = int(input("Quantity: "))
subtotal = unit_price * quantity

if subtotal >= 100 and quantity >= 2:
    total = subtotal * 0.9
else:
    total = subtotal

print(f"Total: {total:.2f}")
```

The example uses multiplication for the subtotal, comparisons for the discount rule, `and` to combine conditions, and `*` again to calculate the discounted total.

## Quick checklist

1. Use `=` to assign and `==` to compare.
2. Choose `/`, `//`, and `%` according to the calculation you need.
3. Use `and`, `or`, and `not` for logical conditions; reserve bitwise operators for bit-level operations.
4. Use `is None` for checking `None`, and `==` for ordinary value comparisons.
5. Add parentheses when operator precedence is not obvious.
