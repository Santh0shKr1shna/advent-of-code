import os
from collections import defaultdict


pos = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}


def calculate_distance(fro, to):
    if fro == to: return 6
    
    if pos[to] > pos[fro]:
        return pos[to] - pos[fro]

    return 6 - (pos[fro] - pos[to])


def part_one(input):
    res = 0

    prev = 'r'

    for i in input:
        res += calculate_distance(prev, i)
        prev = i

    return res

def part_two(input): 
    res = 0
    prev = 'r'

    input = list(input)

    while input:
        if prev in input:
            res += 6
            input.remove(prev)

        else:
            pos_index = (pos[prev] - 1) % 6
            pos_keys = list(pos.keys())

            while pos_index != pos[prev]:
                if pos_keys[pos_index] in input:
                    to = pos_keys[pos_index]
                    res += calculate_distance(prev, to)
                    prev = to
                    input.remove(to)
                    break
                else:
                    pos_index = (pos_index - 1) % 6

    return res


if __name__ == "__main__":
    # Init
    input = ""

    with open(os.path.join(os.path.dirname(__file__), "input.txt")) as file:
        for line in file:
            line = line.strip()

            input = line

    print(part_one(input))
    print(part_two(input))