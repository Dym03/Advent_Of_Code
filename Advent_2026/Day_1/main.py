from collections import Counter
from functools import reduce

def solve(lines: list[str]):
    ids = []
    for line in lines:
        id = int(line.strip())
        ids.append(id)

    counter = Counter(ids)
    part_1 = reduce(lambda x, y: x * y, (x[0] for x in counter.most_common(3)))

    part_2 = reduce(lambda x, y: x * y, (x[0] for x in sorted(counter.items(), key=lambda x: x[1])[:3]))

    return part_1, part_2
    

def read_input(file_name):
    with open(file_name, "r") as file:
        lines = file.readlines()
        return lines

if __name__ == "__main__":
    lines = read_input("input.txt")
    print(solve(lines))