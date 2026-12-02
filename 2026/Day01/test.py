import os
import unittest

from main import part_one, part_two

class TestSuite(unittest.TestCase):
    def setUp(self) -> None:
        file = open(os.path.join(os.path.dirname(__file__), "test.txt"))

        self.inputs = []

        for line in file:
            line = line.strip()

            num = int(line)

            self.inputs.append(num)

        file.close()

    def test_part_one_solution(self):
        expected = 186276
        self.assertEqual(part_one(self.inputs), expected)

    def test_part_two_solution(self):
        expected = 193050
        self.assertEqual(part_two(self.inputs), expected)

if __name__ == "__main__":
    unittest.main()