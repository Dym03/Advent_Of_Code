def solve_part_1():
    pass

def solve_part_2():
    pass

def read_grid(file_name):
    with open(file_name, "r") as file:
        grid = []
        for line in file:
            grid.append(list(line.strip()))
        return grid

def read_input(file_name):
    with open(file_name, "r") as file:
        lines = file.readlines()
        return lines

if __name__ == "__main__":
    # lines = read_input("input.txt")
    grid = read_grid("input.txt")
    width = len(grid[0])
    sum = 1
    for (dx, dy) in [(1, 1), (3, 1), (5, 1), (7, 1), (1, 2)]:
        act_x = 0
        act_y = 0
        trees = 0
        print(dx, dy)
        while act_y < len(grid):
            if grid[act_y][act_x % width] == "#":
                trees += 1

            act_x += dx
            act_y += dy
        
        sum *= trees
    print(sum)