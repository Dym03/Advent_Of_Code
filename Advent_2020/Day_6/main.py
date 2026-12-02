def solve_part_1(lines: list[str]):
    group = set()
    sum = 0
    for line in lines:
        if line == "\n":
            sum += len(group)
            group = set()
        else:
            line = line.strip()
            for c in line:
                group.add(c)
    sum += len(group)
    return sum

def solve_part_2(lines: list[str]):
    group = set()
    sum = 0
    new_group = True
    for line in lines:
        if line == "\n":
            sum += len(group)
            group = set()
            new_group = True
        else:
            line = line.strip()
            if new_group:
                for c in line:
                    group.add(c)
                new_group = False
            else:
                for c in group.copy():
                    if c not in line:
                        group.remove(c)
                        
    sum += len(group)
    return sum

def read_input(file_name):
    with open(file_name, "r") as file:
        lines = file.readlines()
        return lines

if __name__ == "__main__":
    lines = read_input("input.txt")
    print(solve_part_1(lines))