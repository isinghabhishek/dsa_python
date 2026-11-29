# Flowcharts for Python Programs

A **flowchart** is a diagram that shows the steps of an algorithm and the order in which they happen. It is useful to plan a program before writing Python code, especially when the program has decisions or loops.

## Common flowchart symbols

| Symbol | Shape | Purpose | Python equivalent |
| --- | --- | --- | --- |
| Terminator | Oval or rounded box | Marks the start or end | Program entry or exit |
| Process | Rectangle | Performs an action or calculation | Assignment or expression, such as `total = a + b` |
| Input/output | Parallelogram | Reads input or displays a result | `input()` or `print()` |
| Decision | Diamond | Checks a condition and branches | `if`, `elif`, or `while` condition |
| Flowline | Arrow | Shows the direction of execution | The order Python statements run |
| Connector | Small circle or labeled point | Connects separated parts of a diagram | A way to keep a large diagram readable |

Decision branches are commonly labeled **Yes/No** or **True/False**. A loop is shown by an arrow that returns from its body to a decision or loop condition.

## Mapping a flowchart to Python

- Follow arrows in order to write sequential statements.
- Put the actions on each decision branch inside the corresponding `if`, `elif`, or `else` block.
- Indent Python statements to show which branch or loop they belong to.
- For a repeated path, use a `for` or `while` loop and make sure its condition will eventually allow the program to exit.
- Use `input()` for data entered by a person and `print()` for output shown to them.

## Example: check whether a number is even or odd

The flowchart reads an integer, checks whether its remainder after division by 2 is zero, and displays the matching result.

```mermaid
flowchart TD
    A([Start]) --> B[/Input an integer n/]
    B --> C{Is n % 2 == 0?}
    C -- Yes --> D[Display "Even"]
    C -- No --> E[Display "Odd"]
    D --> F([End])
    E --> F
```

Equivalent Python code:

```python
number = int(input("Enter an integer: "))

if number % 2 == 0:
    print("Even")
else:
    print("Odd")
```

The decision in the diagram becomes the `if` condition. When `number % 2 == 0` is true, Python runs the indented `if` block; otherwise, it runs the `else` block.

## Planning checklist

1. Define the problem and identify the expected output.
2. Mark the start and end.
3. Add input and output steps where needed.
4. Add process steps for calculations or assignments.
5. Write each decision as a clear question with labeled branches.
6. Draw loop-back arrows for repetition and check that each loop can finish.
7. Trace the arrows with a few sample inputs before translating the diagram into Python.
