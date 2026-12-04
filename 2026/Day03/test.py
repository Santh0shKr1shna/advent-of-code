import os
import unittest

from main import part_one, part_two

class TestSuite(unittest.TestCase):
    def setUp(self) -> None:
        self.grid = []
        
        with open(os.path.join(os.path.dirname(__file__), "test.txt")) as file:
            for line in file:
                line = line.strip()
                self.grid.append(list(line))

    def test_part_one_solution(self):
        expected = 5
        self.assertEqual(part_one(self.grid), expected)

    def test_part_two_solution(self):
        expected = 6
        self.assertEqual(part_two(self.grid), expected)

if __name__ == "__main__":
    unittest.main()