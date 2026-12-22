import unittest
from tasks import Task, TaskManager


class TestTask(unittest.TestCase):

    def setUp(self):
        self.task = Task(
            1, "Study Python", "Review OOP", "High"
        )

    def test_01_create_task(self):
        self.assertEqual(self.task.id, 1)
        self.assertEqual(self.task.title, "Study Python")
        self.assertEqual(self.task.description, "Review OOP")
        self.assertEqual(self.task.priority, "HIGH")

    def test_02_default_completed(self):
        self.assertFalse(self.task.completed)

    def test_03_complete_task(self):
        self.task.complete()
        self.assertTrue(self.task.completed)

    def test_04_complete_twice(self):
        self.task.complete()
        self.task.complete()
        self.assertTrue(self.task.completed)

    def test_05_change_priority(self):
        self.task.change_priority("MEDIUM")
        self.assertEqual(self.task.priority, "MEDIUM")

    def test_06_normalize_priority(self):
        self.task.change_priority("medium")
        self.assertEqual(self.task.priority, "MEDIUM")

    def test_07_invalid_priority(self):
        with self.assertRaises(ValueError):
            self.task.change_priority("URGENT")

        self.assertEqual(self.task.priority, "HIGH")

    def test_08_invalid_initial_priority(self):
        with self.assertRaises(ValueError):
            Task(2, "Invalid task", "Test", "URGENT")

    def test_09_low_priority(self):
        task = Task(2, "Study SQL", "Learn SQL", "Low")
        self.assertEqual(task.priority, "LOW")

    def test_10_show_info(self):
        self.task.show_info()

    def test_25_update_description_valid(self):
            self.task.update_description("New review OOP")
            self.assertEqual(self.task.description, "New review OOP")
    
    def test_26_update_description_empty(self):
        with self.assertRaises(ValueError):
            self.task.update_description("")

    def test_27_update_description_whitespace(self):
        with self.assertRaises(ValueError):
            self.task.update_description("   ")


class TestTaskManager(unittest.TestCase):

    def setUp(self):
        self.manager = TaskManager()

        self.task1 = Task(
            1, "Study Python", "Review OOP", "High"
        )

        self.task2 = Task(
            2, "Study Django", "Learn models", "Medium"
        )

        self.task3 = Task(
            3, "Study SQL", "Learn databases", "High"
        )

    def test_11_empty_manager(self):
        self.assertEqual(len(self.manager.task), 0)

    def test_12_add_task(self):
        self.manager.add_task(self.task1)
        self.assertEqual(len(self.manager.task), 1)

    def test_13_add_multiple_tasks(self):
        self.manager.add_task(self.task1)
        self.manager.add_task(self.task2)
        self.manager.add_task(self.task3)

        self.assertEqual(len(self.manager.task), 3)

    def test_14_duplicate_task(self):
        self.manager.add_task(self.task1)

        duplicate = Task(
            1, "Another task", "Duplicate ID", "Medium"
        )

        with self.assertRaises(ValueError):
            self.manager.add_task(duplicate)

        self.assertEqual(len(self.manager.task), 1)

    def test_15_find_existing_task(self):
        self.manager.add_task(self.task1)
        self.manager.add_task(self.task2)

        result = self.manager.find_task(2)

        self.assertIs(result, self.task2)

    def test_16_find_missing_task(self):
        self.manager.add_task(self.task1)

        result = self.manager.find_task(99)

        self.assertIsNone(result)

    def test_17_find_in_empty_manager(self):
        result = self.manager.find_task(1)
        self.assertIsNone(result)

    def test_18_remove_task(self):
        self.manager.add_task(self.task1)
        self.manager.add_task(self.task2)

        self.manager.remove_task(1)

        self.assertEqual(len(self.manager.task), 1)
        self.assertNotIn(self.task1, self.manager.task)
        self.assertIn(self.task2, self.manager.task)

    def test_19_remove_missing_task(self):
        self.manager.add_task(self.task1)

        with self.assertRaises(ValueError):
            self.manager.remove_task(99)

        self.assertEqual(len(self.manager.task), 1)

    def test_20_show_tasks(self):
        self.manager.add_task(self.task1)
        self.manager.add_task(self.task2)

        self.manager.show_tasks()

    def test_21_show_completed_tasks(self):
        self.manager.add_task(self.task1)
        self.manager.add_task(self.task2)

        self.task1.complete()

        self.manager.show_completed_tasks()

    def test_22_show_empty_tasks(self):
        self.manager.show_tasks()

    def test_23_no_completed_tasks(self):
        self.manager.add_task(self.task1)
        self.manager.show_completed_tasks()

    def test_24_independent_managers(self):
        another_manager = TaskManager()

        self.manager.add_task(self.task1)

        self.assertEqual(len(self.manager.task), 1)
        self.assertEqual(len(another_manager.task), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)