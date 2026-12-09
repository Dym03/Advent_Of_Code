from enum import Enum

class Tile(Enum):
    OBSTRUCTION = "#"
    DAMAGED_TRACE = "."
    VERTICAL_TRACE = "|"
    HORIZONTAL_TRACE = "-"
    TOP_LEFT_CORNER = "F"
    TOP_RIGHT_CORNER = "7"
    BOTTOM_LEFT_CORNER = "L"
    BOTTOM_RIGHT_CORNER = "J"

    def get_val(self):
        return self.value

    def __str__(self):
        return self.value

    def __repr__(self):
        return str(self)

valid_neighs = [["F", "L", ".", "-"], ["F", "7", ".", "|"], ["7", "J", ".", "-"], ["J", "L", ".", "|"]]
traces = ["|", "-", "F", "7", "L", "J"]
neighs_d = [(-1, 0), (0, -1), (1, 0), (0, 1)]
num_obstructions = 0

class Grid:
    def __init__(self, lines: list[str]):
        self.grid = [[Tile(x) for x in line.strip()] for line in lines]

    def width(self):
        if len(self.grid) > 0:
            return len(self.grid[0])
        else:
            return 0

    def height(self):
        return len(self.grid)

    def set(self, x, y, tile):
        self.grid[y][x] = tile

    def get(self, x, y):
        if x >= 0 and y >= 0 and self.height() > 0 and self.height() > y and self.width() > 0 and self.width() > x:
            return self.grid[y][x]
        return None

    def print(self):
        for line in self.grid:
            for c in line:
                print(c, end="")
            print()

    def neighbours(self, x, y):
        neighs = []
        for dx, dy in neighs_d:
            neighs.append(str(self.get(x + dx, y + dy)))
        return neighs

    def deduce(self, x, y):
        global valid_neighs, neighs_d
        curr = self.get(x, y)
        if curr != Tile.DAMAGED_TRACE:
            return curr

        if x - 1 < 0 and y - 1 < 0:
            return Tile.TOP_LEFT_CORNER
        elif x + 1 >= self.width() and y == 0:
            return Tile.TOP_RIGHT_CORNER
        elif x + 1 >= self.width() and y + 1 >= self.height():
            return Tile.BOTTOM_RIGHT_CORNER
        elif x == 0 and y + 1 >= self.height():
            return Tile.BOTTOM_LEFT_CORNER

        can_connect = []
        is_trace = []
        connectors = []
        neighs = []
        
        for (dx, dy), val_neig in zip(neighs_d, valid_neighs):
            neigh = self.get(x + dx, y + dy)
            if str(neigh) in val_neig:
                can_connect.append(True)
                is_trace.append(str(neigh) in traces)
                if str(neigh) != ".":
                    connectors.append(str(neigh)) 
            else:
                can_connect.append(False)
                is_trace.append(False)

        if can_connect == [True, True, False, False]:
            return Tile.BOTTOM_RIGHT_CORNER
        elif can_connect == [True, False, True, False]:
            return Tile.HORIZONTAL_TRACE
        elif can_connect == [True, False, False, True]:
            return Tile.TOP_RIGHT_CORNER
        elif can_connect == [False, True, True, False]:
            return Tile.BOTTOM_LEFT_CORNER
        elif can_connect == [False, True, False, True]:
            return Tile.VERTICAL_TRACE
        elif can_connect == [False, False, True, True]:
            return Tile.TOP_LEFT_CORNER
            
        
        if can_connect[0] and can_connect[1] and is_trace[0] and is_trace[1]:
            return Tile.BOTTOM_RIGHT_CORNER
        elif can_connect[0] and can_connect[2] and is_trace[0] and is_trace[2]:
            return Tile.HORIZONTAL_TRACE
        elif can_connect[0] and can_connect[3] and is_trace[0] and is_trace[3]:
            return Tile.TOP_RIGHT_CORNER
        elif can_connect[1] and can_connect[2] and is_trace[1] and is_trace[2]:
            return Tile.BOTTOM_LEFT_CORNER
        elif can_connect[1] and can_connect[3] and is_trace[1] and is_trace[3]:
            return Tile.VERTICAL_TRACE
        elif can_connect[2] and can_connect[3] and is_trace[2] and is_trace[3]:
            return Tile.TOP_LEFT_CORNER
        
        return curr

    def count_time(self):
        time_map = {"|" : 2, "-" : 3, "F" : 5, "7" : 7, "L" : 11, "J" : 13}
        time_sum = 0
        for y in range(self.height()):
            for x in range(self.width()):
                pos_factor = (1 + y + x * 1000)
                act = str(self.get(x, y))
                if act in time_map:
                    time_sum += time_map[act] * pos_factor
        return time_sum

    def can_be_placed(self, x, y, tile):
        neighs = self.neighbours(x, y)
        dirs = CONNECTIONS[tile]
        for i, (dx, dy) in enumerate(neighs_d):
            if (dx, dy) in dirs:
                # This side MUST be able to connect (valid trace or unresolved '.')
                if neighs[i] not in valid_neighs[i]:
                    return False
            else:
                # This side MUST NOT be a fixed trace pointing into (x, y)
                if neighs[i] in must_connect_from[i]:
                    return False
        return True
            
must_connect_from = [{"F", "L", "-"}, {"F", "7", "|"}, {"7", "J", "-"}, {"J", "L", "|"}]        
            

def solve_part_1(grid: Grid):
    damaged_tiles = []
    for y in range(grid.height()):
        for x in range(grid.width()):
            if grid.get(x, y) == Tile.DAMAGED_TRACE:
                damaged_tiles.append((x, y))

    change = True
    deduced_tiles = []
    while change:
        change = False
        new_damaged_tiles = []
        for (x, y) in damaged_tiles:
            deduced = grid.deduce(x, y)
            if deduced != Tile.DAMAGED_TRACE:
                grid.set(x, y, deduced)
                deduced_tiles.append((x, y))
                change = True
            else:
                new_damaged_tiles.append((x, y))
        damaged_tiles = new_damaged_tiles
    return deduced_tiles

def traverse_grid(grid: Grid, start_pos: tuple[int, int], visited: set[int], x: int, y: int):
    global num_obstructions
    if (x, y) == start_pos and (len(visited) + num_obstructions) == grid.height() * grid.width():
        return True
    if (x, y) in visited or x < 0 or x >= grid.width() or y < 0 or y >= grid.height():
        return False


    visited.add((x, y))
    act = str(grid.get(x, y))

    if act == "-":
        return traverse_grid(grid, start_pos, visited, x - 1, y) or traverse_grid(grid, start_pos, visited, x + 1, y)
    elif act == "|":
        return traverse_grid(grid, start_pos, visited, x, y - 1) or traverse_grid(grid, start_pos, visited, x, y + 1)
    elif act == "F":
        return traverse_grid(grid, start_pos, visited, x, y + 1) or traverse_grid(grid, start_pos, visited, x + 1, y)
    elif act == "7":
        return traverse_grid(grid, start_pos, visited, x - 1, y) or traverse_grid(grid, start_pos, visited, x, y + 1)
    elif act == "L":
        return traverse_grid(grid, start_pos, visited, x + 1, y) or traverse_grid(grid, start_pos, visited, x, y - 1)
    elif act == "J":
        return traverse_grid(grid, start_pos, visited, x - 1, y) or traverse_grid(grid, start_pos, visited, x, y - 1)

    return False


# def is_valid_grid(grid):
#     visited = set()
#     return traverse_grid(grid, (0, 0), visited, 0, 0)

CONNECTIONS = {
    "-": {(-1, 0), (1, 0)},
    "|": {(0, -1), (0, 1)},
    "F": {(1, 0), (0, 1)},
    "7": {(-1, 0), (0, 1)},
    "L": {(1, 0), (0, -1)},
    "J": {(-1, 0), (0, -1)},
}

def is_valid_grid(grid: Grid) -> bool:
    total_traces = grid.width() * grid.height() - num_obstructions

    start = (0, 0)
    curr = start
    prev = None
    visited = set()

    while True:
        visited.add(curr)
        x, y = curr
        act = str(grid.get(x, y))
        if act not in CONNECTIONS:
            return False

        # Find a connected neighbor that isn't where we just came from
        next_pos = None
        for dx, dy in CONNECTIONS[act]:
            nx, ny = x + dx, y + dy
            if (nx, ny) == prev:
                continue
            neigh = str(grid.get(nx, ny))
            # Verify the neighbor actually connects BACK to (x, y)
            if neigh in CONNECTIONS and (-dx, -dy) in CONNECTIONS[neigh]:
                next_pos = (nx, ny)
                break

        if next_pos is None:
            return False
        if next_pos == start:
            return len(visited) == total_traces
        if next_pos in visited:
            return False

        prev, curr = curr, next_pos

def solve_part_2(grid: Grid, x, y):
    while y < grid.height() and grid.get(x, y) != Tile.DAMAGED_TRACE:
        x += 1
        if x >= grid.width():
            x = 0
            y += 1

    if y == grid.height():
        return is_valid_grid(grid)
    
    
    for tile in traces:
        if grid.can_be_placed(x, y, tile):
            grid.set(x, y, Tile(tile))
            deduced_tiles = solve_part_1(grid)
            if solve_part_2(grid, x + 1, y):
                return True
        
            for dx, dy in deduced_tiles:
                grid.set(dx, dy, Tile.DAMAGED_TRACE)
            grid.set(x, y, Tile.DAMAGED_TRACE)
    return False


def read_input(file_name):
    with open(file_name, "r") as file:
        lines = file.readlines()
        return lines

if __name__ == "__main__":
    lines = read_input("input.txt")
    grid = Grid(lines)
    solve_part_1(grid)
    for y in range(grid.height()):
        for x in range(grid.width()):
            if grid.get(x, y) == Tile.OBSTRUCTION:
                num_obstructions += 1
    grid.print()
    p1 = grid.count_time()

    solve_part_2(grid, 0, 0)

    p2 = grid.count_time()
    grid.print()
    print(p2)
