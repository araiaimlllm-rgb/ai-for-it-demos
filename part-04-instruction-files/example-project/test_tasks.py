import unittest

from tasks import add_task


class AddTaskTest(unittest.TestCase):
    def test_add_task_gives_next_id_and_not_done(self):
        tasks = add_task([], "buy milk")
        self.assertEqual(tasks, [{"id": 1, "title": "buy milk", "done": False}])

    def test_add_task_does_not_change_the_old_list(self):
        old = []
        add_task(old, "buy milk")
        self.assertEqual(old, [])


if __name__ == "__main__":
    unittest.main()
