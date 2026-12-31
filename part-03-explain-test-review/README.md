# Part 3: explain, test and review a small function

The function is `average()` in `stats.py`. The first version is in `stats_first_version.py`.

## 1. Explain

```
Explain line by line for a beginner, in plain words: return sum(numbers) / len(numbers)
```
For a SQL reader: `Explain this query in plain words for a non-coder: SELECT city, COUNT(*) FROM orders GROUP BY city`

## 2. Test

```
Write unit tests for average(). Cover normal inputs and edge cases. Use unittest. Names only.
```
Tester version: `Requirement: a username must be 3 to 12 letters. List edge cases in a table.`

## 3. Review

```
Review average(). Look for bugs and unclear names. Give 3 problems, each with a fix.
```
Manager version: `Explain this change for a non-coder in 2 sentences, then list 2 risks. Change: average([]) now returns 0.`

## 4. Run it yourself

```
cd part-03-explain-test-review
python3 stats_first_version.py   # see the ZeroDivisionError
python3 -m unittest              # run the tests for the fixed version
```

An AI can be wrong. Run the code, read it, and ask for a second look. Break the function on purpose and check that a test fails.
