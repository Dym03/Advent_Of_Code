from itertools import product, combinations_with_replacement
import math
from functools import reduce, cache
                
def apply_button_op(num, button):
    button = button[1:-1]
    str_num = str(num)
    
    if button.isdigit() and len(str_num) < 4:
        str_num += str(button)
        num = int(str_num)
    elif button[0] == "*":
        new_num = num * int(button[1:])
        if len(str(new_num)) <= 4:
            num = new_num
    elif button[0] == "/":
        num = math.floor(num / int(button[1:])) 
    elif button.count('-') > 0:
        str_num = str_num.replace(button[0], button[3])            
        num = int(str_num)
    elif button == "bksp":
        str_num = str_num[:-1]
        if len(str_num) > 0:
            num = int(str_num)
        else: 
            num = 0
    elif button == "oct":
        oct_num = int(oct(num)[2:])
        if len(str(oct_num)) <= 4:
            num = oct_num
        str_num = str(num)

    return num

@cache
def get_number_from_buttons_v2(buttons: tuple[str]):
    if len(buttons) == 0:
        return 0
    prefix = buttons[:-1]
    num = get_number_from_buttons_v2(prefix)

    num = apply_button_op(num, buttons[-1])
    return num


def solve_part_1(line: str):
    options = line.strip().split(" ")
    l = 3
    distinct = set()
    for i in range(l + 1):
        for c in product(options, repeat=i):            
            distinct.add(get_number_from_buttons_v2(c))

    print(distinct)
    return reduce (lambda x, y: x + y, distinct)

def solve_part_2(line: str):
    options = line.strip().split(" ")
    distinct = {0}
    frontier = {0}
    distinct_sum = 0
    change = True
    while change:
        new_frontier = set()
        change = False
        for num in frontier:
            for op in options:
                new_num = apply_button_op(num, op)
                if new_num not in distinct:
                    new_frontier.add(new_num)
                    distinct.add(new_num)
                    distinct_sum += new_num
                    change = True
        frontier = new_frontier

    return distinct_sum

def read_input(file_name):
    with open(file_name, "r") as file:
        lines = file.readlines()
        return lines

if __name__ == "__main__":
    lines = read_input("input.txt")
    print(solve_part_1(lines[0]))
    print(solve_part_2(lines[0]))