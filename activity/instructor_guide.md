# String Reversal Trace: Instructor Guide

**Topic:** Strings

**Format:** Pairs

## Learning Goals

By the end of the activity, students will be able to:

1. **Find** the character at a given index of a string, with the knowledge that indices start at 0 and the last index is one less than the length.
2. **Trace** a loop that builds a new string with concatenation, keeping track of the string's value after every iteration.

## Targeting Misconceptions

1. Counting positions from 1, or confusing an index (a number) with the character at the index.
2. Thinking a string being built in a loop resets each iteration, or changes when nothing is added.

## Materials

- `student_worksheet.md` (one printed copy per pair)
- One computer per pair to run the code at the end of step 1 and in step 4
- The program on the board
- A blank copy of the step 1 trace table on the board, for the wrap-up

## Before Class
- Print one worksheet per pair.
- Write the program and a blank trace table on the board.
- Make sure students have a way to run Python code, such as Thonny.

## How To Run The Activity

| Time | Instructor | Students |
|---|---|---|
| 2 min | Put the program on the board. Explain that partners will trace it by hand and **must not run it yet**. | Read the program with their partner. |
| 8 min | Walk around and look at the tables. Do not give answers; ask "What does `new` hold right now?" Note which pairs show either misconception (see "What To Look For"). | **Step 1:** fill in the trace table and write a prediction, then run the code and correct their table. |
| 4 min | Walk around and listen for answers to question 4. | **Step 2:** answer the index questions. |
| 4 min | Ask one or two pairs to share their answers to step 3 with the class. | **Step 3:** write their explanations. |
| 4 min | Ask a pair to share their prediction before anyone runs the code. | **Step 4:** predict the output for `"hi there"`, then run it to check. |
| 3 min | Wrap up: fill in the trace table on the board with the class's help, point out the row at index 4, and ask "What does this program do to any phrase?" | Compare their table with the board and answer the wrap-up question. |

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

**Step 4:** The program prints `erehtih`. It reverses the phrase and leaves out the spaces. (Because "race car" reads the same backwards, step 1 alone does not show that the program reverses, so step 4 makes this clear.)

## What To Look For

### Misconception 1: counting positions from 1

| Step | An accurate response | A response that shows the misconception |
|---|---|---|
| Step 1 | The first row has `index` 0 and `phrase[index]` `r` | The first row has `index` 1, or `phrase[index]` `a` |
| Step 2, question 2 | `phrase[0]` is `r` | `phrase[0]` is `a` (the second character) |
| Step 2, question 4 | `phrase[8]` gives an error, because the last index is 7 | `phrase[8]` is `r` (the last character) |

**Follow-up questions to ask:**
- "How many characters are in the phrase? So what is the last index?"
- "If the first character is at index 0, where is the second one?"
- Point to the index row of the trace table: "What number does the loop start at?"

### Misconception 2: thinking the string resets or changes when nothing is added

| Step | An accurate response | A response that shows the misconception |
|---|---|---|
| Step 1 | `new` grows every row: `r`, `ar`, `car`, `ecar`... | Each row shows only the current letter (for example, `c` instead of `car` at index 2) |
| Step 1, index 4 | `new` stays `ecar` | `new` changes (for example, `ecar ` with a space) or is left blank |
| Step 3, question 1 | "Nothing was added, so `new` kept its old value" | "`new` became empty" or "`new` got a space" |
| Step 3, question 2 | "It gives the loop a starting value to add onto" | "It doesn't matter" or "it resets `new` each time" |

**Follow-up questions to ask:**
- "Look at the right side of `new = phrase[index] + new`. Which value of `new` does it use?"
- "Was the line inside the `if` run at index 4? So did `new` change?"
- "Where in the program is `new` set back to `""`? Is that line inside the loop?"

### Signs a pair has understood

- They explain the index 4 row in their own words, without being prompted.
- They predict `erehtih` correctly in step 4 before running the code.
- They can describe what the program does to any phrase: it reverses it and removes the spaces.