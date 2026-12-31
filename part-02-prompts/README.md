# Part 2: prompts with context, task and format

All examples are made up. Try each one in the AI tool you picked, then change one thing and compare.

## The three parts

- **Context:** what the code or text is, and where it lives.
- **Task:** what you want done.
- **Format:** how the answer should look.

## Developer: a bug

Vague: `Fix my code`

Better:
```
Python function in a toy shop app. apply_discount(50, 20) should give 40, but I get -50.
Code: price - price * percent / 10
Find the bug. Answer in 3 lines and show the fix.
```
Run `python3 toy_shop_buggy.py`, then compare with `toy_shop.py`.

## Developer: an error

```
ValueError: invalid literal for int() with base 10: '$25'
I tried int(price). I want the reason and a fix.
```
Steps: paste the full error, say what you tried, say what you want. Remove passwords, keys and names first.

## Tester

```
Requirement: a coupon gives 10% off orders over $50. Write 5 test cases as a table.
```

## Analyst

```
Summarize in 3 bullets: decision, owner, date.
Notes: search fix ships 1/15, Maya owns it, payments page still in testing.
```

## Manager

```
Draft a 3-line status update. Done: search fix. Next: payments testing, 60% done.
Risk: slow test server. Plain tone.
```

## Follow-ups

- `Could anything else make the total wrong? Give me 2 ideas.`
- `Explain it simply.`
- `Show a smaller example.`

## Practice tonight

Pick a made-up task, write context, task and format, compare with a vague prompt, then ask two follow-ups.

Always check the answer: run the code and read it yourself.

```
cd part-02-prompts && python3 -m unittest
```
