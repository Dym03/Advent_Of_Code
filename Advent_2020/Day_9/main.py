def solve_part_1(lines):
    preable = [int(x) for x in lines[:25]]
    for line in lines[25:]:
        needle = int(line)
        valid = False
        for preable_1 in preable[:]:
            for preable_2 in preable[1:]:
                if preable_1 != preable_2 and preable_1 + preable_2 == needle:
                    preable.pop(0)
                    preable.append(needle)
                    valid = True
                    break
            if valid:
                break
        if not valid:
            return needle
    return 0
                    

     

def solve_part_2(lines, needle):
    for begin in range(len(lines)):
        for end in range(begin + 1, len(lines)):
            num_set = [int(x) for x in lines[begin:end]]
            sum_of_set = sum(num_set)
            if sum_of_set == needle:
                return max(num_set) + min(num_set)
            elif sum_of_set > needle:
                break
    return -1

def read_input(file_name):
    with open(file_name, "r") as file:
        lines = file.readlines()
        return lines

if __name__ == "__main__":
    lines = read_input("input.txt")
    needle = 1124361034
    print(solve_part_1(lines))
    print(solve_part_2(lines, needle))