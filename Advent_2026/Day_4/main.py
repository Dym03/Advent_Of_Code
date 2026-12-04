from itertools import combinations_with_replacement, permutations, product

def can_generate_barcode(line, min_instruction):
    for (i, c) in enumerate(line):
        if c != min_instruction[i % len(min_instruction)] and c != "?":
            return False
    return True
    
def solve_part_1(lines: list[str]):
    instructions = 0
    for line in lines:
        line = line.strip()
        chars = {x for x in line}
        if len(chars) <= 2 and "?" in chars:
            instructions += 1
        else:
            chars = chars - {"?"}
            found = False
            for l in range(len(chars), len(line) + 1):
                for c in product(chars, repeat=l): 
                    if can_generate_barcode(line, c):
                        instructions += len(c)
                        found = True
                        break
                if found:
                    break

    return instructions

def solve_part_2(line:str):
    for i in range(1, len(line)):
        solution = ["" for _ in range(i)]
        for (index, c) in enumerate(line):
            if solution[index % i] in ["?", ""]:
                solution[index % i] = c 
        if can_generate_barcode(line, solution):
            return len(solution)

    return -1


def read_input(file_name):
    with open(file_name, "r") as file:
        lines = file.readlines()
        return lines

if __name__ == "__main__":
    lines = read_input("input.txt")
    print(solve_part_1(lines))
    barcode = "".join([line.strip() for line in lines])
    print(solve_part_2(barcode))
    