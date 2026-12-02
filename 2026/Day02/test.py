import os
import unittest

from main import part_one, part_two

class TestSuite(unittest.TestCase):
    def setUp(self) -> None:
        file = open(os.path.join(os.path.dirname(__file__), "test.txt"))

        self.input = ""

        for line in file:
            line = line.strip()

            self.input = line

        file.close()

    def test_part_one_solution(self):
        expected = 16
        self.assertEqual(part_one(self.input), expected)

    def test_part_two_solution(self):
        input1 = "rybryb"
        expected1 = 32
        self.assertEqual(part_two(input1), expected1)

        input2 = "vrvbvg"
        expected2 = 33
        self.assertEqual(part_two(input2), expected2)

        input3 = "groovyyoyo"
        expected3 = 55
        self.assertEqual(part_two(input3), expected3)

        input4 = "roygbvroygbvroygbv"
        expected4 = 103
        self.assertEqual(part_two(input4), expected4)

if __name__ == "__main__":
    unittest.main()