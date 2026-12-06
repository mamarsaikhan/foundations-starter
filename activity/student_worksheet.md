# String Reversal Trace: Student Worksheet

**Names:** _____________ and _____________

Work with your partner. **Do not run the code until step 1 tells you to.**

## Program

```
def main():
    phrase = "race car"
    new = ""
    for index in range(len(phrase)):
        if phrase[index] != " ":
            new = phrase[index] + new
    print(new)
    
main()
```

## Step 1: Predict and Trace

Trace the program by hand. For each iteration of the loop, fill in one row.
Write what `new` holds **at the end** of that iteration.
If nothing is added, write the value `new` still has.

| Iteration | `index` | `phrase[index]` | Added? (Yes/No) | `new` after this iteration |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |
| 6 | | | | |
| 7 | | | | |
| 8 | | | | |

**Prediction:** What will `print(new)` show? _____________

**Now run the code.** Did your prediction match? If not, find the first row where your table went wrong and fix it.

## Step 2: Index Questions

Answer without running any code.

1. What is `len(phrase)`? _____________
2. What is `phrase[0]`? _____________
3. What is `phrase[4]`? _____________
4. What is `phrase[8]`? _____________

Explain your answer to question 4 in one sentence:
___________________________________________________

## Step 3: Explain The String Builder

1. What happened to `new` at index 4? Why?
___________________________________________________

2. Why does `new` start as `""` (the empty string)? What would happen if we deleted that line?
___________________________________________________

## Step 4: Apply It

Change the first line of `main` to `phrase = "hi there"`.
**Before running the code**, predict what the program will print:
___________________________________________________

Now run it. Was your prediction right? What does the program do to any phrase you give it?
___________________________________________________