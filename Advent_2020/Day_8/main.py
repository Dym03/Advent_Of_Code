def solve_part_1(lines: list[str]):
    acc = 0
    curr_index = 0
    visited_lines = set()

    while True:
        if curr_index == len(lines):
            print(acc)
            break

        tokens = lines[curr_index].strip().split()
        op, offset = tokens[0], int(tokens[1])
        if curr_index in visited_lines:
            break
        
        visited_lines.add(curr_index)
        
        if op == "nop":
            visited_lines.add(curr_index)
            curr_index += 1
        elif op == "acc":
            acc += offset
            curr_index += 1
        elif op == "jmp":
            curr_index += offset

    return acc
    
def read_input(file_name):
    with open(file_name, "r") as file:
        lines = file.readlines()
        return lines

if __name__ == "__main__":
    lines = read_input("input.txt")
    print(solve_part_1(lines))

    for i in range(len(lines)):
        if lines[i].count("nop") > 0:
            lines[i] = lines[i].replace("nop", "jmp")
            solve_part_1(lines)
            lines[i] = lines[i].replace("jmp", "nop")
        elif lines[i].count("jmp") > 0:
            lines[i] = lines[i].replace("jmp", "nop")
            solve_part_1(lines)
            lines[i] = lines[i].replace("nop", "jmp")