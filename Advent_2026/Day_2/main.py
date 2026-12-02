def solve_part_1(lines):
    curr_index = 0
    chars = "roygbv"
    dist = 0
    for c in lines[0]:
        if c == chars[curr_index]:
            dist += 6
        else:
            char_index = chars.index(c)
            jump_dist = char_index - curr_index
            curr_index = char_index
            if jump_dist < 0:
                jump_dist += 6
            dist += jump_dist
    return(dist)

value_map = {
    'r' : 0,
    'v' : 1,
    'b' : 2,
    'g' : 3,
    'y' : 4,
    'o' : 5,
 }

def solve_part_2(lines:list[str]):
    line = lines[0]
    chars = [x for x in line]
    chars.sort(key=lambda x: value_map[x])
    line = "".join(chars)
    lines[0] = line
    return solve_part_1(lines)

def read_input(file_name):
    with open(file_name, "r") as file:
        lines = file.readlines()
        return lines

if __name__ == "__main__":
    lines = read_input("input.txt")
    print(solve_part_1(lines))
    print(solve_part_2(lines))