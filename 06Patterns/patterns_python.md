# Printing Patterns with Python

Pattern problems print shapes or number sequences using repeated characters. They are a practical way to learn loops, nested loops, and how to reason about rows and columns.

## The row-and-column approach

For most patterns:

1. The **outer loop** controls the current row.
2. The **inner loop** controls what is printed on that row.
3. After the inner loop finishes, print a newline to move to the next row.

In Python, `print()` ends with a newline by default. Use `end=""` or `end=" "` to keep printing on the same line.

## Left-aligned triangle

For row `r`, print `r` stars:

```python
rows = 5

for row in range(1, rows + 1):
    for column in range(row):
        print("*", end=" ")
    print()
```

Output:

```text
*
* *
* * *
* * * *
* * * * *
```

The inner loop runs once on row 1, twice on row 2, and so on.

## Inverted triangle

Start with `rows` stars and remove one on each following row:

```python
rows = 5

for row in range(rows, 0, -1):
    for column in range(row):
        print("*", end=" ")
    print()
```

Output:

```text
* * * * *
* * * *
* * *
* *
*
```

The third argument to `range` is the step. Here `-1` counts down, and the stop value `0` is excluded.

## Right-aligned triangle

Print leading spaces before the stars. The number of spaces decreases as the row number increases:

```python
rows = 5

for row in range(1, rows + 1):
    for space in range(rows - row):
        print(" ", end=" ")
    for column in range(row):
        print("*", end=" ")
    print()
```

Output:

```text
        *
      * *
    * * *
  * * * *
* * * * *
```

Each leading space is printed with a following space, matching the width of each `"* "` pair.

## Pyramid

A pyramid has an odd number of stars on each row: 1, 3, 5, and so on. For row `r`, that count is `2 * r - 1`.

```python
rows = 5

for row in range(1, rows + 1):
    for space in range(rows - row):
        print(" ", end="")
    for star in range(2 * row - 1):
        print("*", end="")
    print()
```

Output:

```text
    *
   ***
  *****
 *******
*********
```

## Number triangle

Use the row and column values to decide which number to print:

```python
rows = 5

for row in range(1, rows + 1):
    for number in range(1, row + 1):
        print(number, end=" ")
    print()
```

Output:

```text
1
1 2
1 2 3
1 2 3 4
1 2 3 4 5
```

## Planning a new pattern

Before coding, write down:

- How many rows should be printed?
- How many spaces or symbols belong on each row?
- Does that count increase, decrease, or stay constant?
- What should the inner loop print on each iteration?
- Where should each row end?

For example, a triangle with `rows = 4` has 1, 2, 3, and 4 symbols. A pyramid with four rows has 1, 3, 5, and 7 stars, with 3, 2, 1, and 0 leading spaces.

## Common mistakes

- Remember that `range(start, stop)` excludes `stop`; use `rows + 1` when counting through `rows`.
- Put the newline `print()` outside the inner loop so each row is printed on one line.
- Check the loop bounds for the first and last rows.
- Use `end=""` or `end=" "` for characters within a row, then call `print()` to end that row.

## Quick checklist

1. Use the outer loop for rows.
2. Work out the symbol and space counts for a few rows by hand.
3. Use the inner loop for each row's repeated output.
4. Test small values such as 1, 2, and 4 before using larger patterns.
