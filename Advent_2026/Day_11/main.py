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
    


# def solve_part_2(lines: list[str]):
#     possible_nums = {2026}
#     for line in lines[::-1]:
#         next_possible_nums = set()
#         tokens = line.strip().split("if")
#         equation = tokens[0][6:].split(" ")
#         op = equation[1]
#         num = int(equation[0]) if equation[0][1:].isdigit() else int(equation[2])
#         for possible_num in possible_nums:
#             acc = 0
#             if len(tokens) == 1:
#                 if num < 0:
#                     op = "-"
#                 acc = resolve_equation(possible_num, equation, op, num)
#             elif len(tokens) == 2:
#                 statement = tokens[1].strip().split(" ")
#                 sttm_op = statement[1]
#                 sttm_num = int(statement[0]) if statement[0][1:].isdigit() else int(statement[2])
#                 if sttm_op == ">":
#                     if possible_num > sttm_num:
#                         acc = resolve_equation(possible_num, equation, op, num)
#                 elif sttm_op == "<":
#                     if possible_num < sttm_num:
#                         acc = resolve_equation(possible_num, equation, op, num)
                        
#                 else:
#                     print("Unknown statement op")
#             next_possible_nums.add(acc)
#         print(next_possible_nums)
    
def solve_part_2_z3(lines:list[str]):
    vars = []
    for i in range(len(lines)):
        vars.append(Int(f'{i}'))

    s = Solver()
    x = Int("x")
    for (idx, line) in enumerate(lines[::-1]):
        tokens = line.strip().split("if")
        equation = tokens[0][6:].split(" ")
        op = equation[1]
        num = int(equation[0]) if equation[0][1:].isdigit() else int(equation[2])
        next_var = vars[idx + 1] if idx + 1 < len(lines) else x
        if len(tokens) == 1:
            if op == "-":
                if equation[0][1:].isdigit():            
                    s.add(vars[idx] == num - next_var)
                else:
                    s.add(vars[idx] == next_var - num)
            elif op == "+":
                s.add(vars[idx] == num + next_var)
        elif len(tokens) == 2:
            statement = tokens[1].strip().split(" ")
            sttm_op = statement[1]
            sttm_num = int(statement[0]) if statement[0][1:].isdigit() else int(statement[2])
            if op == "-":
                if equation[0][1:].isdigit():
                    if sttm_op == ">":
                        s.add(vars[idx] == If(next_var > sttm_num, num - next_var, next_var))
                    elif sttm_op == "<":
                        s.add(vars[idx] == If(next_var < sttm_num, num - next_var, next_var))
                else:
                    if sttm_op == "<":
                        s.add(vars[idx] == If(next_var < sttm_num, next_var - num, next_var))
                    elif sttm_op == ">":
                        s.add(vars[idx] == If(next_var > sttm_num, next_var - num, next_var))
            elif op == "+":
                if sttm_op == "<":
                    s.add(vars[idx] == If(next_var < sttm_num, next_var + num, next_var))
                elif sttm_op == ">":
                    s.add(vars[idx] == If(next_var > sttm_num, next_var + num, next_var))
        #     elif sttm_op == "<":
        #         if possible_num < sttm_num:
    s.add(vars[0] == 2026)
    solutions = []
    while s.check() == sat:
        val = s.model()[x]
        solutions.append(val.as_long())  
        s.add(x != val)
        print(len(solutions))

    return len(solutions)
                    




def read_input(file_name):
    with open(file_name, "r") as file:
        lines = file.readlines()
        return lines

if __name__ == "__main__":
    lines = read_input("input.txt")
    print(solve_part_1(lines))
    solve_part_2_z3(lines)

#16851096608460 Wrong