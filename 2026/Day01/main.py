import os
from collections import defaultdict

def part_one(inputs):
    freq = defaultdict(int)

    for i in inputs:
        freq[i] += 1

    a = [None, 0]
    b = [None, 0]
    c = [None, 0]

    for key, val in freq.items():
        if val > c[1]:
            if val > b[1]:
                c = b
                if val > a[1]:
                    b = a
                    a = [key, val]
                else:
                    b = [key, val]
            else:
                c = [key, val]

    return a[0] * b[0] * c[0]

def part_two(inputs):
    freq = defaultdict(int)
    
    for i in inputs:
        freq[i] += 1

    a = [None, 1000]
    b = [None, 1000]
    c = [None, 1000]

    for key, val in freq.items():
        if val < c[1]:
            if val < b[1]:
                c = b
                if val < a[1]:
                    b = a
                    a = [key, val]
                else:
                    b = [key, val]
            else:
                c = [key, val]

    return a[0] * b[0] * c[0]

# Init
inputs = []

with open(os.path.join(os.path.dirname(__file__), "input.txt")) as file:
    for line in file:
        line = line.strip()

        num = int(line)

        inputs.append(num)

print(part_one(inputs))
print(part_two(inputs))