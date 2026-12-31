# Part 4: reusable instruction files

`example-project/` is a tiny to-do app with two instruction files:

- `.github/copilot-instructions.md` is read by GitHub Copilot when the file sits in the repository's `.github` folder (see the [GitHub docs](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions)).
- `AGENTS.md` is read by some other tools. Names differ from tool to tool, the idea is the same.

GitHub reads these files only from the **root of a repository**. So copy `example-project/` into a new personal practice repository to try them. Here they are just examples.

## Try it

1. Copy `example-project/` into a new folder and open it in your editor.
2. Ask: `Add a function that marks a task as done.`
3. Ask the same thing in a new chat **without** the instruction files (move them away).
4. Compare: with the file you should see a one-line summary, code, a test and how to run it.

If the AI ignores a rule, make the rule shorter, remove rules that clash, and try again in a new chat.

```
cd part-04-instruction-files/example-project && python3 -m unittest
```
