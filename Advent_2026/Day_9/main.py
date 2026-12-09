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


class RollbackUF:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.size = [1] * n
        self.history = []  # stores (child, old_parent, old_parent_size)

    def find(self, x: int) -> int:
        while self.parent[x] != x:
            x = self.parent[x]
        return x

    def union(self, a: int, b: int) -> bool:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False

        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra

        self.history.append((rb, ra, self.size[ra]))
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        return True

    def checkpoint(self) -> int:
        return len(self.history)

    def rollback(self, cp: int):
        while len(self.history) > cp:
            child, parent, old_size = self.history.pop()
            self.parent[child] = child
            self.size[parent] = old_size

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
            

def solve_part_1(grid: Grid, uf: RollbackUF = None, total_traces: int = 0):
    damaged_tiles = [
        (x, y)
        for y in range(grid.height())
        for x in range(grid.width())
        if grid.get(x, y) == Tile.DAMAGED_TRACE
    ]

    change = True
    deduced_tiles = []
    while change:
        change = False
        new_damaged_tiles = []
        for (x, y) in damaged_tiles:
            deduced = grid.deduce(x, y)
            if deduced != Tile.DAMAGED_TRACE:
                # Check if this deduced tile is actually legal and doesn't close a sub-loop
                if not grid.can_be_placed(x, y, str(deduced)):
                    return False, deduced_tiles
                grid.set(x, y, deduced)
                deduced_tiles.append((x, y))
                if uf is not None and not try_connect_tile(grid, uf, x, y, str(deduced), total_traces):
                    return False, deduced_tiles
                change = True
            else:
                new_damaged_tiles.append((x, y))
        damaged_tiles = new_damaged_tiles

    return True, deduced_tiles

# def traverse_grid(grid: Grid, start_pos: tuple[int, int], visited: set[int], x: int, y: int):
#     global num_obstructions
#     if (x, y) == start_pos and (len(visited) + num_obstructions) == grid.height() * grid.width():
#         return True
#     if (x, y) in visited or x < 0 or x >= grid.width() or y < 0 or y >= grid.height():
#         return False


#     visited.add((x, y))
#     act = str(grid.get(x, y))

#     if act == "-":
#         return traverse_grid(grid, start_pos, visited, x - 1, y) or traverse_grid(grid, start_pos, visited, x + 1, y)
#     elif act == "|":
#         return traverse_grid(grid, start_pos, visited, x, y - 1) or traverse_grid(grid, start_pos, visited, x, y + 1)
#     elif act == "F":
#         return traverse_grid(grid, start_pos, visited, x, y + 1) or traverse_grid(grid, start_pos, visited, x + 1, y)
#     elif act == "7":
#         return traverse_grid(grid, start_pos, visited, x - 1, y) or traverse_grid(grid, start_pos, visited, x, y + 1)
#     elif act == "L":
#         return traverse_grid(grid, start_pos, visited, x + 1, y) or traverse_grid(grid, start_pos, visited, x, y - 1)
#     elif act == "J":
#         return traverse_grid(grid, start_pos, visited, x - 1, y) or traverse_grid(grid, start_pos, visited, x, y - 1)

#     return False

# Recursion depth overflow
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

def find_mrv_cell(grid: Grid) -> tuple[int, int, list[str]] | None:
    best_cell = None
    best_options = None

    for y in range(grid.height()):
        for x in range(grid.width()):
            if grid.get(x, y) != Tile.DAMAGED_TRACE:
                continue

            options = [t for t in traces if grid.can_be_placed(x, y, t)]
            count = len(options)

            if count == 0:
                return (x, y, [])
            if best_options is None or count < len(best_options):
                best_cell = (x, y, options)
                best_options = options
                if count == 1:
                    return best_cell

    return best_cell

def cell_id(grid: Grid, x: int, y: int) -> int:
    return y * grid.width() + x

def try_connect_tile(grid: Grid, uf: RollbackUF, x: int, y: int, tile_str: str, total_traces: int) -> bool:
    """Connects (x, y) to its placed neighbors. Returns False if it creates a premature loop."""
    cid = cell_id(grid, x, y)
    for dx, dy in CONNECTIONS[tile_str]:
        nx, ny = x + dx, y + dy
        neigh = str(grid.get(nx, ny))
        # Only union if the neighbor is already a placed trace (not '.' or '#')
        if neigh in CONNECTIONS:
            nid = cell_id(grid, nx, ny)
            if not uf.union(cid, nid):
                if uf.size[uf.find(cid)] != total_traces:
                    return False
    return True

def init_uf(grid: Grid) -> tuple[RollbackUF, int]:
    total_traces = 0
    uf = RollbackUF(grid.width() * grid.height())

    for y in range(grid.height()):
        for x in range(grid.width()):
            act = str(grid.get(x, y))
            if act != "#":
                total_traces += 1
            if act in CONNECTIONS:
                # Only check right (1, 0) and down (0, 1) to avoid double-adding edges
                for dx, dy in ((1, 0), (0, 1)):
                    if (dx, dy) in CONNECTIONS[act]:
                        nx, ny = x + dx, y + dy
                        neigh = str(grid.get(nx, ny))
                        if neigh in CONNECTIONS and (-dx, -dy) in CONNECTIONS[neigh]:
                            uf.union(cell_id(grid, x, y), cell_id(grid, nx, ny))

    return uf, total_traces

def solve_part_2(grid: Grid, uf: RollbackUF, total_traces: int):
    mrv = find_mrv_cell(grid)
    if mrv is None:
        return is_valid_grid(grid)
    
    x, y, options = mrv
    
    for tile in options:
        cp = uf.checkpoint()
        grid.set(x, y, Tile(tile))

        if try_connect_tile(grid, uf, x, y, tile, total_traces):
            ok, deduced_tiles = solve_part_1(grid, uf, total_traces)
            if ok and solve_part_2(grid, uf, total_traces):
                return True
            for dx, dy in deduced_tiles:
                grid.set(dx, dy, Tile.DAMAGED_TRACE)

        grid.set(x, y, Tile.DAMAGED_TRACE)
        uf.rollback(cp)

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
    uf, total_traces = init_uf(grid)
    solve_part_2(grid, uf, total_traces)

    p2 = grid.count_time()
    grid.print()
    print(p2)
