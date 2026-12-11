from z3 import Int, Solver, sat, If

def resolve_equation(acc, equation, op, num):
    if op == "-":
        if equation[0][1:].isdigit():            
            acc = num - acc
        else:
            acc -= num
    elif op == "+":
        acc = num + acc
    else:
        print("Unknown Op")

    return acc
    

def solve_part_1(lines: list[str]):
    acc = 2026
    for line in lines:
        tokens = line.strip().split("if")
        equation = tokens[0][6:].split(" ")
        op = equation[1]
        num = int(equation[0]) if equation[0][1:].isdigit() else int(equation[2])
        if len(tokens) == 1:
            acc = resolve_equation(acc, equation, op, num) 
        elif len(tokens) == 2:
            statement = tokens[1].strip().split(" ")
            sttm_op = statement[1]
            sttm_num = int(statement[0]) if statement[0][1:].isdigit() else int(statement[2])
            if sttm_op == ">":
                if acc > sttm_num:
                    acc = resolve_equation(acc, equation, op, num)
            elif sttm_op == "<":
                if acc < sttm_num:
                    acc = resolve_equation(acc, equation, op, num)
            else:
                print("Unknown statement op")
    return acc
    

def merge_ranges(ranges: list[tuple[int, int]]):
    if len(ranges) == 0:
        print("Wtf", ranges)
        return []
    ranges.sort(key = lambda x: x[0])
    new_ranges = []
    curr = ranges[0]
    for (idx, range) in enumerate(ranges[1:]):
        if curr[0] <= range[0] - 1 <= curr[1] or curr[0] <= range[0] <= curr[1]:
            curr = (curr[0], max(curr[1], range[1]))
        else:
            new_ranges.append(curr)
            curr = range

    new_ranges.append(curr)

    return new_ranges

def solve_part_2(lines: list[str]):
    possible_ranges = [(2026, 2026)]
    for line in lines[::-1]:
        next_possible_ranges = []
        tokens = line.strip().split("if")
        equation = tokens[0][6:].split(" ")
        op = equation[1]
        num = int(equation[0]) if equation[0][1:].isdigit() else int(equation[2])
        for possible_range in possible_ranges:
            next_possible_range = ()
            not_taken_branch = ()
            if len(tokens) == 1:
                if op == "+":
                    next_possible_range = (possible_range[0] - num, possible_range[1] - num)
                else:
                    next_possible_range = (num - possible_range[1], num - possible_range[0])
            elif len(tokens) == 2:
                statement = tokens[1].strip().split(" ")
                sttm_op = statement[1]
                sttm_num = int(statement[0]) if statement[0][1:].isdigit() else int(statement[2])
                not_taken_branch = ()
                if sttm_op == ">":
                    not_taken_branch = (possible_range[0], min(possible_range[1], sttm_num))
                    if op == "+":
                        next_possible_range = (possible_range[0] - num, possible_range[1] - num)
                    else:
                        next_possible_range = (num - possible_range[1], num - possible_range[0])
                    next_possible_range = (max(next_possible_range[0], sttm_num + 1), next_possible_range[1])
                elif sttm_op == "<":
                    not_taken_branch = (max(possible_range[0], sttm_num), possible_range[1])
                    if op == "+":
                        next_possible_range = (possible_range[0] - num, possible_range[1] - num)
                    else:
                        next_possible_range = (num - possible_range[1], num - possible_range[0])
                    next_possible_range = (next_possible_range[0],  min(next_possible_range[1], sttm_num))
                else:
                    print("Unknown statement op")
            if len(not_taken_branch) > 0 and not_taken_branch[0] <= not_taken_branch[1]:
                next_possible_ranges.append(not_taken_branch)
            if next_possible_range[0] <= next_possible_range[1]:
                next_possible_ranges.append(next_possible_range)
    
        next_possible_ranges = merge_ranges(next_possible_ranges)
        possible_ranges = next_possible_ranges

    return sum(list(map(nums_in_range ,possible_ranges)))
    
# def solve_part_2_z3(lines:list[str]):
#     vars = []
#     for i in range(len(lines)):
#         vars.append(Int(f'{i}'))

#     s = Solver()
#     x = Int("x")
#     for (idx, line) in enumerate(lines[::-1]):
#         tokens = line.strip().split("if")
#         equation = tokens[0][6:].split(" ")
#         op = equation[1]
#         num = int(equation[0]) if equation[0][1:].isdigit() else int(equation[2])
#         next_var = vars[idx + 1] if idx + 1 < len(lines) else x
#         if len(tokens) == 1:
#             if op == "-":
#                 if equation[0][1:].isdigit():            
#                     s.add(vars[idx] == num - next_var)
#                 else:
#                     s.add(vars[idx] == next_var - num)
#             elif op == "+":
#                 s.add(vars[idx] == num + next_var)
#         elif len(tokens) == 2:
#             statement = tokens[1].strip().split(" ")
#             sttm_op = statement[1]
#             sttm_num = int(statement[0]) if statement[0][1:].isdigit() else int(statement[2])
#             if op == "-":
#                 if equation[0][1:].isdigit():
#                     if sttm_op == ">":
#                         s.add(vars[idx] == If(next_var > sttm_num, num - next_var, next_var))
#                     elif sttm_op == "<":
#                         s.add(vars[idx] == If(next_var < sttm_num, num - next_var, next_var))
#                 else:
#                     if sttm_op == "<":
#                         s.add(vars[idx] == If(next_var < sttm_num, next_var - num, next_var))
#                     elif sttm_op == ">":
#                         s.add(vars[idx] == If(next_var > sttm_num, next_var - num, next_var))
#             elif op == "+":
#                 if sttm_op == "<":
#                     s.add(vars[idx] == If(next_var < sttm_num, next_var + num, next_var))
#                 elif sttm_op == ">":
#                     s.add(vars[idx] == If(next_var > sttm_num, next_var + num, next_var))
#         #     elif sttm_op == "<":
#         #         if possible_num < sttm_num:
#     s.add(vars[0] == 2026)
#     solutions = []
#     while s.check() == sat:
#         val = s.model()[x]
#         solutions.append(val.as_long())  
#         s.add(x != val)
#         print(len(solutions))

#     return len(solutions)
                    

def nums_in_range(range):
    return range[1] - range[0] + 1


def read_input(file_name):
    with open(file_name, "r") as file:
        lines = file.readlines()
        return lines

if __name__ == "__main__":
    lines = read_input("input.txt")
    print(solve_part_1(lines))
    # solve_part_2_z3(lines)
    print(solve_part_2(lines))

#16851096608460 Wrong