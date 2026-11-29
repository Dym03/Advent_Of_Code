def solve_part_1():
    pass

def solve_part_2():
    pass

def read_input(file_name):
    with open(file_name, "r") as file:
        lines = file.readlines()
        return lines

if __name__ == "__main__":
    lines = read_input("input.txt")
    valid_passwords_p1 = 0
    valid_passwords_p2 = 0
    for line in lines:
        tokens = line.strip().split()
        a,b = tokens[0].strip().split("-")
        char = tokens[1].strip()[0]
        password = tokens[2].strip()

        if int(a) <= password.count(char) <= int(b):
            valid_passwords_p1 += 1

        if (password[int(a) - 1] == char and password[int(b) - 1] != char) or (password[int(a) - 1] != char and password[int(b) - 1] == char):
            valid_passwords_p2 += 1

    print(valid_passwords_p1)
    print(valid_passwords_p2)