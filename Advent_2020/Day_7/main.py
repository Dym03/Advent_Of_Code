from functools import reduce


def number_of_bags(bag_name, bag_contains):
    count = 1
    for (c, bag) in bag_contains[bag_name]:
        count += c * number_of_bags(bag, bag_contains)
    
    return count


def solve_part_1(lines: list[str]):
    can_contain_gold = {}
    bag_contains = {}
    for line in lines:
        tokens = [x.strip() for x in line.split("contain")]
        bag_name = tokens[0].removesuffix("s")
        if tokens[1].count("shiny gold") > 0:
            can_contain_gold[bag_name] = True
        else:
            can_contain_gold[bag_name] = False
        if tokens[1].count("no other") > 0:
            bags = []
        else:
            bags = [(int(x.strip()[0]), x[2:].removesuffix(".").removesuffix("s").strip()) for x in tokens[1].split(",")]

        bag_contains[bag_name] = bags

    change = True
    while change:
        change = False
        for (bag, can_contain) in can_contain_gold.items():
            if not can_contain:
                for (c, contained_bag) in bag_contains[bag]:
                    if can_contain_gold[contained_bag]:
                        can_contain_gold[bag] = True
                        change = True

    return reduce(lambda x, y: x + y, can_contain_gold.values()), number_of_bags("shiny gold bag", bag_contains) - 1


def solve_part_2():
    pass

def read_input(file_name):
    with open(file_name, "r") as file:
        lines = file.readlines()
        return lines

if __name__ == "__main__":
    lines = read_input("input.txt")
    print(solve_part_1(lines))
