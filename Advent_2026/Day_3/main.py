def solve_part_1(lines:list[str]):
    lines = [x.strip() for x in lines]
    num_squares = 0
    for (y, line) in enumerate(lines):
        for (x, c) in enumerate(line):
            next_tree = x
            if c == "#":
                while next_tree + 1 < len(line) and c in line[next_tree + 1:]:
                    next_tree = line.find(c, next_tree + 1)
                    dx = next_tree - x
                    if y + dx < len(lines) and lines[y + dx][x] == "#" and lines[y + dx][next_tree] == "#":
                        num_squares += 1
    return num_squares

def solve_part_2(lines:list[str]):
    lines = [x.strip() for x in lines]
    num_squares = 0
    for (y, line) in enumerate(lines):
        for (x, c) in enumerate(line):
            if c == "#":
                for (y_2, line_2) in enumerate(lines[y:], y):
                    next_tree = x
                    while next_tree + 1 < len(line) and c in line_2[next_tree + 1:]:
                        next_tree = line_2.find(c, next_tree + 1)
                        dx = next_tree - x
                        dy = y_2 - y
                        if (y + dy + dx < len(lines) and next_tree - dy >= 0 and lines[y + dy + dx][next_tree - dy] == "#"
                                and x - dy >= 0 and y + dx < len(lines) and lines[y + dx][x - dy] == "#"):
                                num_squares += 1
                            
    return num_squares
                    
#     return num_squares

def read_input(file_name):
    with open(file_name, "r") as file:
        lines = file.readlines()
        return lines

if __name__ == "__main__":
    lines = read_input("input.txt")
    p1 = solve_part_1(lines)
    print(p1)
    print(solve_part_2(lines))