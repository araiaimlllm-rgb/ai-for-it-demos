"""A tiny to-do list used in Part 4. Made up. Ask an AI to add functions here, with and without the instruction files."""


def add_task(tasks, title):
    """Return a new list with a task added. Each task is a dict with id, title and done."""
    return tasks + [{"id": len(tasks) + 1, "title": title, "done": False}]
