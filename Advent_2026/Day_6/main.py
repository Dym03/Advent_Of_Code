import math

def solve_part_1(lines: list[str]):
    graph = dict()
    for line in lines:
        tok = line.strip().split("-")
        origin = tok[0]
        dest = tok[1].split(",")
        if origin not in graph:
            graph[origin] = dest
        else:
            for d in dest:
                graph[origin].append(d)
        for d in dest:
            if d not in graph:
                graph[d] = [origin]
            else:
                graph[d].append(origin)

    corners = []
    for p, value in graph.items():
        if len(value) == 2:
            corners.append(p)

    for p in graph:
        dists, _ = bfs(graph, p)
        dist = {dists[x] for x in corners}
        if len(dist) == 1:
            return p, graph
    
    return 0, graph

def bfs(graph, root):
    queue = [root]
    visited = {root}
    distances = {root : 0}
    paths = {p : [root] for p in graph}
    while len(queue) > 0:
        v = queue.pop(0)

        for n in graph[v]:
            if n not in visited:
                queue.append(n)
                visited.add(n)
                paths[n] = paths[v] + [n]
                distances[n] = distances[v] + 1


    return distances, paths

def print_graph(graph):
    for line in graph:
        print(line)


def solve_part_2(center: str, graph: dict[str:list[str]]):
    corners = []
    edges = []
    for p, value in graph.items():
        num_neigbours = len(value)
        if num_neigbours == 2:
            corners.append(p)
        if num_neigbours == 3:
            edges.append(p)

    dists, _ = bfs(graph, corners[0])
    corner_dists = [(dists[p], p) for p in corners]
    corner_dists.sort(key=lambda x: x[0])

    corners = [x[1] for x in corner_dists]
    br = corners[3]
    bl = corners[2]
    tl = corners[0]
    tr = corners[1]
    corners[0] = tl#bl#br
    corners[1] = bl#br#tr
    corners[2] = br#tr#tl
    corners[3] = tr#tl#bl

    graph_size = int(math.sqrt(len(graph.keys())))
    G = [[" " for x in range(graph_size)] for y in range(graph_size)]

    return create_border(graph, set(), corners, 0, graph_size, G)


def create_border(graph: dict[str: list[str]], visited, corners, corner_pos, size, graph_str):
    if size == 1:
        graph_str[corner_pos][corner_pos] = corners[0]
        return graph_str
    new_corners = []

    corner_combs = [(0, 1), (1, 2), (2, 3), (3, 0)]
    corner_locs = [(corner_pos, corner_pos), (corner_pos + size - 1, corner_pos), (corner_pos + size - 1, corner_pos + size - 1), (corner_pos, corner_pos + size - 1)]
    dirs = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    
    for (c1, c2), (corner_x, corner_y), (dx, dy)  in zip(corner_combs, corner_locs, dirs):
        dists, paths = bfs(graph, corners[c1])
    
        for p in paths[corners[c2]]:
            graph_str[corner_y][corner_x] = p
            corner_x += dx
            corner_y += dy
            visited.add(p)

    for (c1, c2) in corner_combs:
        dists, paths = bfs(graph, corners[c1])
        new_corners.append(next(x[0] for x in dists.items() if x[1] == 2 and x[0] not in visited))
    
    return create_border(graph, visited, new_corners, corner_pos + 1, size - 2, graph_str)



def read_input(file_name):
    with open(file_name, "r") as file:
        lines = file.readlines()
        return lines

if __name__ == "__main__":
    lines = read_input("input.txt")
    p1, graph = solve_part_1(lines)
    print(p1)
    graph_str = solve_part_2(p1, graph)
    locs = [() for c in range(3)]
    for (y, line) in enumerate(graph_str):
        for (x, c) in enumerate(line):
            if (c in ["1", "2", "3"]):
                locs[int(c) - 1] = (x, y)
            if c == "2026":
                print(x, y)

    if locs[0][0] - locs[1][0] == 18 and locs[0][1] - locs[1][1] == -29 and locs[0][0] - locs[2][0] == -9 and locs[0][1] - locs[2][1] == -5:
        print("Solution")    
    for (i, c) in enumerate(locs):
        print(i + 1, c)
