# Homework: Even-Odd Grid (Nested Loops)

In this homework, you will write a program that prints a grid of symbols.
The user chooses how many rows and columns the grid has, and each cell's
symbol depends on whether its row and column numbers are even.

## Learning Outcomes

By completing this homework, you will be able to:

1. **Write** nested loops that visit every row and column position in a grid.
2. **Print** a grid with each row on its own line, using an inner loop to keep values
    on the same line and starting a new line after each row.
    
You will also practice using the remainder operator (`%`) and conditionals to decide a value
at each position.

## Overview

Rows and columns are numbered starting from **0**. Each cell in the grid gets one of three symbols:

| Symbol | When |
|---|---|
| `#` | **both** the row number and the column number are even |
| `+` | **exactly one** of them is even |
| `.` | **neither** of them is even |

Remember: 0 counts as even.

For example, a grid with 3 rows and 4 columns looks like this:

```
# + # +
+ . + .
# + # +
```

## Instructions

You will work in the file `Marla_HW.py`. There are three tasks:

1. Complete the `cell_symbol` function, which decides the symbol for one cell.
2. Complete the `print_grid` function, which uses nested loops to print the whole grid.
3. Complete the `main` function, which asks the user for the grid size and lets them make more grids.

The function `get_size` is **already written for you**. Do not change it.

Here is an example of the expected printout for a full run of the program:

```
How many rows? abc
Please enter a positive whole number.
How many rows? 3
How many columns? 4
# + # +
+ . + .
# + # +
Make another grid? (y/n): y
How many rows? 2
How many columns? 5
# + # + #
+ . + . +
Make another grid? (y/n): n
Goodbye!
```

You are expected to add a **docstring** to every function you complete.
Replace each `""" Add Your DocString Here """` and add a few short **comments** explaining your code.

### Provided: `get_size(prompt)`

This function is given to you. It asks the user a question (the `prompt`), and keeps asking until the user types a whole number greater than 0.
It then **returns** that number as an `int`.

Example: `nrows = get_size("How many rows? ")` asks "How many rows? " and stores the answer in `nrows`.

### Task 1: `cell_symbol(row, col)`

This function receives a row number and a column number, and **returns** the symbol for that cell as a string.
It does not print anything.

The steps to complete this function are shown below:

1. Remove the `pass` keyword.
2. Check whether `row` is even, and whether `col` is even. A number is even if dividing it by 2 leaves no remainder (`number % 2 == 0`).
3. **Return** `"#"` if both are even, `"+"` if exactly one is even, and `"."` if neither is.

There is more than one way to do step 3.
For example, you could count how many of the two numbers are even, or you could use an `if` / `elif` / `else` chain that checks the conditions directly.

To check your function, these calls should return:

| Call | Returns |
|---|---|
| `cell_symbol(0, 0)` | `"#"` |
| `cell_symbol(0, 1)` | `"+"` |
| `cell_symbol(1, 0)` | `"+"` |
| `cell_symbol(1, 1)` | `"."` |

### Task 2: `print_grid(nrows, ncols)`

This function receives the number of rows and columns and **prints** the whole grid. It does not return anything.

The steps to complete this function are shown below:

1. Remove the `pass` keyword.
2. Create an **outer loop** that goes through each row number, from 0 to `nrows - 1`.
3. Inside it, create an **inner loop** that goes through each column number, from 0 to `ncols - 1`.
4. Inside the inner loop, call `cell_symbol(row, col)` and print the symbol it returns, followed by a space, **without** starting a new line. Tip: `print(..., end=" ")` prints without starting a new line.
5. After the inner loop finishes (but still inside the outer loop), start a new line so the next row begins underneath. Tip: an empty `print()` starts a new line.

Be careful with indentation: the step 5 line should run **once per row**, not once per symbol.

### Task 3: `main()`

This function runs the program. It should repeat until the user chooses to stop.

The steps to complete this function are shown below:

1. Remove the `pass` keyword.
2. Create a loop that repeats the following steps:
    1. Call `get_size` with the prompt `"How many rows? "` and store the result in `nrows`.
    2. Call `get_size` with the prompt `"How many columns? "` and store the result in `ncols`.
    3. Call `print_grid` with `nrows` and `ncols`.
    4. Ask the user `"Make another grid? (y/n): "`.
    5. If the answer is anything other than `y`, stop the loop.
3. After the loop ends, print `Goodbye!`.

## Tips
1. `range(n)` gives the numbers 0, 1, 2, ..., n - 1, which matches how the rows and columns are numbered.
2. `%` gives the remainder of a division, so `7 % 2` is `1` and `8 % 2` is `0`.
3. A function that **returns** a value (like `cell_symbol`) hands it back to the line that called it; it does not show it on the screen.
4. Test `cell_symbol` on its own first, using the table in Task 1, before writing `print_grid`.

## Notes on creation

1. `Marla_HW_solution.py` is a fully completed version of the homework. It is not the only way to complete the exercise, just one way to do it.
2. `Marla_HW.py` is the starter version of the homework that students receive.