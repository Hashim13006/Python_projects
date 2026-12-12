# grade-book

Reads a text file with one `name,score` per line and prints each student's
letter grade, the class average, and the highest and lowest scores.

## Run

From inside this folder:

```
python grade_book.py
```

Type the file name, for example `scores.txt`, when asked.

## File format

```
Ali,85
Sara,92
```

Scores are whole numbers from 0 to 100. Blank lines are ignored.
A bad line stops the program with a message that includes the line number.

## Test

```
python -m pytest -q
```

## Grades

A: 90 and above, B: 80-89, C: 70-79, D: 60-69, F: below 60.