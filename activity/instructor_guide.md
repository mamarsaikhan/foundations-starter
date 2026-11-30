# String Reversal Trace: Instructor Guide (Prototype I outline)

**Topic:** Strings

**Format:** pairs

## Learning Goals

By the end of the activity, students will be able to:

1. **Find** the character at a given index of a string, with the knowledge that indices start at 0 and the last index is one less than the length.
2. **Trace** a loop that builds a new string with concatenation, keeping track of the string's value after every iteration.

## Targeting Misconceptions

1. **Counting positions from 1**, or confusing an index (a number) with the character at the index.
2. **Thinking a string being built in a loop resets each iteration, or changes when nothing is added.**

## Materials

- `student_worksheet.md` (one printed copy per pair)
- One computer per pair to run the code at the end of step 1
- The program on the board

## How To Run The Activity

| Time | Instructor | Students |
|---|---|---|
| 2 min | Put the program on the board. Explain that partners will trace it by hand and **must not run it yet**. | Read the program with their partner. |
| 8 min | Walk around and look at the tables. Do not give answers; ask "What does `new` hold right now?" | **Step 1:** fill in the trace table and write a prediction, then run the code and correct their table. |
| 4 min | Walk around and listen for answers to question 4. | **Step 2:** answer the index questions. |
| 4 min | Ask one or two pairs to share their answers to step 3 with the class. | **Step 3:** write their explanations. |
| 2 min | Wrap up: write the correct trace table on the board and point out the row at index 4. | Compare with the board. |

## Answer Key

**Step 1:**

| Iteration | `index` | `phrase[index]` | Added? | `new` |
|---|---|---|---|---|
| 1 | 0 | r | Yes | r |
| 2 | 1 | a | Yes | ar |
| 3 | 2 | c | Yes | car |
| 4 | 3 | e | Yes | ecar |
| 5 | 4 | (space) | No | ecar |
| 6 | 5 | c | Yes | cecar |
| 7 | 6 | a | Yes | acecar |
| 8 | 7 | r | Yes | racecar |

Output: `racecar`

**Step 2:**
1. `len(phrase)` is 8.
2. `phrase[0]` is `r`.
3. `phrase[4]` is a space.
4. `phrase[8]` gives an error, because there is no index 8. 

**Step 3:**
1. At index 4, the character is a space, so the `if` condition is False, nothing is added, and `new` keeps its previous value, `ecar`.
2. `new` starts as `""` so there is a starting value to add characters onto. Without it, `new` would not exist the first time the loop uses it, and Python would give an error.

## What To Look For (First Draft)

| If a student... | They may believe... |
|---|---|
| Says `phrase[0]` is `a`, or `phrase[8]` is `r` | Positions are counted from 1 (misconception 1) |
| Writes only the current letter in each row (for example, `c` at index 2 instead of `car`) | `new` starts over each iteration (misconception 2) |
| Changes `new`, or leaves it blank, at index 4 | Skipping a character still changes `new` (misconception 2) |

*This will be expanded in Prototype II: more detail on follow-up questions for each misconception.*