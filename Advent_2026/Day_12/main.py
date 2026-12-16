from enum import Enum
import math
import heapq

class Tile(Enum):
    PATH = "."
    OBSTRUCTION = "#"

    def __str__(self):
        return self.value

    def __repr__(self):
        return str(self)

class Mode(Enum):
    NAME = 0
    RECURSE = 1
    MUNDANE = 2

class Dir(Enum):
    RIGHT = (1, 0)
    UP = (0, -1)
    DOWN = (0, 1)
    LEFT = (-1, 0)

    def __str__(self):
        return self.name

    def __repr__(self):
        return str(self)

class Graph:
    def __init__(self, mundane: list[str], recursive: list[str]):
        self.graph = [[Tile(c) for c in line.strip()] for line in mundane]
        self.recurse = [[c for c in line.strip()] for line in recursive]
        self.reachable_tiles = {}

    def width(self):
        if self.height() > 0:
            return len(self.graph[0])
        else:
            return -1

    def height(self):
        return len(self.graph)

    def set(self, x, y, c):
        self.graph[y][x] = c

    def get(self, x, y):
        if self.in_bounds(x, y):
            return self.graph[y][x]
        
        return None

    def in_bounds(self, x, y):
        return x >= 0 and y >= 0 and x < self.width() and y < self.height()

    def possible_outs(self):
        center_y, center_x = math.ceil(self.height() / 2 - 1), math.ceil(self.width() / 2 - 1)
                # LEFT, DOWN, UP, RIGHT
        return [(0, center_y), (center_x, self.height() - 1), (center_x, 0), (self.width() - 1, center_y)]

    def init_reach(self):
        for (prev_dir, start) in zip(Dir, self.possible_outs()):
            self.reachable_tiles[prev_dir] = bfs(self, start)

    def __str__(self):
        output = ""
        for line in self.graph:
            output += f"{line}\n"
        output += "\n"
        for line in self.recurse:
            output += f"{line}\n"

        output += "\n" + str(self.reachable_tiles) + "\n"    
        return output

    def __repr__(self):
        return str(self)

def bfs(G: Graph, start: tuple[int, int]):
    visited = {start}
    queue = [start]

    possible_ends = G.possible_outs()

    reachable_dirs = []
    dirs_dx_dy = [d.value for d in Dir]
    dirs = [d for d in Dir]
    dists = {start: 0}

    while len(queue) > 0:
        (act_x, act_y) = queue.pop(0)
        if (act_x, act_y) != start and (act_x, act_y) in possible_ends:
            reachable_dirs.append((dirs[::-1][possible_ends.index((act_x, act_y))], dists[(act_x, act_y)]))
        for (dx, dy) in dirs_dx_dy:
            next_x, next_y = (act_x + dx, act_y + dy)
            next_tile = G.get(next_x, next_y) 
            if next_tile is not None and (next_x, next_y) not in visited and next_tile != Tile.OBSTRUCTION:
                queue.append((next_x, next_y))
                visited.add((next_x, next_y))
                dists[(next_x, next_y)] = dists[(act_x, act_y)] + 1

    return reachable_dirs

def dijkstra(G: Graph, start: tuple[int, int], prev_table, start_dir = Dir.RIGHT):
    tie = 0
    queue = [(0, tie, start[0], start[1], start_dir)]
    best_dist = {}
    best_dist[(start[0], start[1], start_dir)] = 0
    exits = {}

    while len(queue) > 0:
        cost, _, x, y, entry_dir = heapq.heappop(queue)
        if cost > best_dist[(x, y, entry_dir)]:
            continue
        act_tile = G.recurse[y][x]
        for exit_dir, cross_cost in prev_table[act_tile][entry_dir]:
            exit_cost = cross_cost + cost
            dx, dy = exit_dir.value
            (nx, ny) = (x + dx, y + dy)
            if not G.in_bounds(nx, ny) and (x, y) in G.possible_outs():
                exits[exit_dir] = min(exits.get(exit_dir, math.inf), exit_cost)
            elif G.in_bounds(nx, ny):
                next_cost = exit_cost + 1
                next_entry_dir = exit_dir
                if next_cost < best_dist.get((nx, ny, next_entry_dir), math.inf):
                    best_dist[(nx, ny, next_entry_dir)] = next_cost
                    tie += 1
                    heapq.heappush(queue, (next_cost, tie, nx, ny, next_entry_dir))

    return list(exits.items())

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
    Gs = {}
    mode = Mode.NAME
    name = ""
    mundane = []
    recurse = []
    for line in lines:
        if line.startswith("Room"):
            name = line.strip().split(" ")[1][1]
            mode = Mode.NAME

        if line == "\n":
            mode = Mode((mode.value + 1) % 3)
            if mode == Mode.NAME:
                Gs[name] = Graph(mundane, recurse)
                Gs[name].init_reach()
                mundane = []
                recurse = []

        elif mode == Mode.MUNDANE:
            mundane.append(line)
        elif mode == Mode.RECURSE:
            recurse.append(line)

    prev_table = {name: g.reachable_tiles for name, g in Gs.items()}
    for depth in range(9):
        next_table = {}
        for room_name, G in Gs.items():
            next_table[room_name] = {}
            for start_dir, start_pos in zip(Dir, G.possible_outs()):
                next_table[room_name][start_dir] = dijkstra(G, start_pos, prev_table, start_dir)
        prev_table = next_table

    print(prev_table['T'][Dir.RIGHT])
    # print(Gs)
    