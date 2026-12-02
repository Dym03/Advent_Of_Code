import math

def solve_part_1(lines: list[str]):
    max_sum = 0
    seat_ids = []
    for line in lines:
        row, seat = line[:7], line[7:]
        rid_max = 127
        rid_min = 0
        sum = 0
        for r in row:
            if r == "F":
                rid_max = rid_max - math.ceil((rid_max - rid_min) / 2.0)
            elif r == "B":
                rid_min = rid_max - math.floor((rid_max - rid_min) / 2.0)

        sid_max = 7
        sid_min = 0

        for s in seat:
            if s == "L":
                sid_max = sid_max - math.ceil((sid_max - sid_min) / 2.0)
            elif s == "R":
                sid_min = sid_max - math.floor((sid_max - sid_min) / 2.0)

        sum = rid_max * 8 + sid_max
        seat_ids.append(sum)
        max_sum = max(max_sum, sum)
    return max_sum, seat_ids


def solve_part_2(seat_ids: list[int]):
    seat_ids.sort()
    for i, s in enumerate(seat_ids[1:-1]):
        if seat_ids[i + 2] == s + 2:
            return s + 1
        


def read_input(file_name):
    with open(file_name, "r") as file:
        lines = file.readlines()
        return lines

if __name__ == "__main__":
    lines = read_input("input.txt")

    p1, seat_ids = solve_part_1(lines)
    print(solve_part_2(seat_ids))