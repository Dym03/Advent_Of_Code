import math 

def solve_part_1(lines: list[str]):
    seed = lines[0].strip().split(" ")[1]
    pas_start = int(lines[1].split(": ")[1])
    pas_length = int(lines[2].split(": ")[1])
    whole_password = seed
    step = 1
    while len(whole_password) < pas_start + pas_length:
        start = step - 1
        end = start + step
        whole_password += whole_password[start: end][::-1]
        step += 1

    return whole_password[pas_start - 1: pas_start + pas_length - 1], seed, pas_start, pas_length

def solve_part_2(seed, pas_start, pas_length):
    pas_start_full = pas_start + 100000000000000
    output_str = ""

    for i in range(pas_start_full, pas_start_full + pas_length):
        act = get_seed_index(i, len(seed))
        output_str += seed[act - 1]
    return output_str

def get_seed_index(number, seed_length):
    if number < seed_length:
        return number

    num_steps = math.ceil((-1 + math.sqrt(1 + 8 * (number - seed_length)))/ 2)
    s = seed_length + 1
    
    for i in range(num_steps):
        s += i

    next_index = number - s


    return get_seed_index(num_steps * 2 - 1 - next_index, seed_length)

def read_input(file_name):
    with open(file_name, "r") as file:
        lines = file.readlines()
        return lines

if __name__ == "__main__":
    lines = read_input("input.txt")
    p1, seed, pas_start, pas_length = solve_part_1(lines)
    print(p1)
    print(solve_part_2(seed, pas_start, pas_length))