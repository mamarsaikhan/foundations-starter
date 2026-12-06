# Learning by Crafting - Marla Amarsaikhan

This repository contains two resources for a future CSC110 class: a homework assignment on **nested loops** and an in-class activity on **strings**.

*Current stage: Prototype II.*

## Homework: Nested Loops - "Even-Odd Grid"
Students write a program that prints a grid of symbols. Each cell's symbol depends on its position: `#` if both of its row and column numbers are even, `+` if exactly one is even, and `.` if neither is (rows and columns start at 0).

### Learning Outcomes

Students will be able to:
1. **Write** nested loops that visit every row and column position in a grid.
2. **Print** a grid with each row on its own line, using an inner loop to keep values
    on the same line and starting a new line after each row.
    
### Files

- `homework/README.md`: student instructions
- `homework/Marla_HW.py`: starter code (what students receive)
- `homework/Marla_HW_solution.py`: example solution

### How To Run

From the repository folder, run:

```
python3 homework/Marla_HW_solution.py
```

Or open `homework/Marla_HW_solution.py` in Thonny and click Run.

## In-class Activity: Strings - "String Reversal Trace"

In pairs, students trace a loop that reverses a phrase and skips spaces, filling in a table of each iteration before running the code to check.

### Misconceptions Addressed

1. Counting positions from 1, or confusing an index (a number) with the character at the index.
2. Thinking a string being built in a loop resets each iteration, or changes when nothing is added.

### Files

- `activity/instructor_guide.md`: learning goals, materials, step-by-step guide, answer key, and what to look for
- `activity/student_worksheet.md`: the worksheet students fill in