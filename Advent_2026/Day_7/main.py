from z3 import Int, Solver, sat

loc_coords = dict()
to_be_calced = []
def solve_part_1(lines: list[str]):    
    for line in lines:
        tokens = line.split()
        loc_name = tokens[0]
        if "at" in tokens:
            coords = tokens[3].split(",")
            x, y = int(coords[0]), int(coords[1])
            loc_coords[loc_name] = (x, y)
        elif "from" in tokens:
            coords = tokens[2].split(",")
            x, y = int(coords[0]), int(coords[1])
            origin = tokens[4] 
            if origin in loc_coords:
                loc_coords[loc_name] = (loc_coords[origin][0] + x, loc_coords[origin][1] + y)
            else:
                to_be_calced.append((loc_name, x, y, origin))
        elif "between" in tokens:
            A, B = tokens[3], tokens[5]
            if A in loc_coords and B in loc_coords:
                loc_coords[loc_name] = (int((loc_coords[A][0] + loc_coords[B][0]) / 2), int((loc_coords[A][1] + loc_coords[B][1]) / 2))
            else:
                to_be_calced.append((loc_name, A, B))

    while "SHOVEL" not in loc_coords:
        n = to_be_calced.pop(0)
        loc_name = n[0]
        if len(n) == 3:
            A, B = n[1], n[2]
            if A in loc_coords and B in loc_coords:
                loc_coords[loc_name] = (int((loc_coords[A][0] + loc_coords[B][0]) / 2), int((loc_coords[A][1] + loc_coords[B][1]) / 2))
            else:
                to_be_calced.append(n)
        if len(n) == 4:
            x, y = n[1], n[2]
            origin = n[3]
            if origin in loc_coords:
                loc_coords[loc_name] = (loc_coords[origin][0] + x, loc_coords[origin][1] + y)
            else:
                to_be_calced.append(n)

    # Try to solve P2, but if it have cycles then it doesn't work
    # while "X" not in loc_coords:
    #     n = to_be_calced.pop(0) 
    #     loc_name = n[0]
    #     if len(n) == 3:
    #         A, B = n[1], n[2]
    #         if A in loc_coords and B in loc_coords:
    #             loc_coords[loc_name] = (int((loc_coords[A][0] + loc_coords[B][0]) / 2), int((loc_coords[A][1] + loc_coords[B][1]) / 2))
    #         else:
    #             if loc_name in loc_coords and A in loc_coords:
    #                 loc_coords[B] = (2 * loc_coords[loc_name][0] - loc_coords[A][0], 2 * loc_coords[loc_name][1] - loc_coords[A][1])
    #             elif loc_name in loc_coords and B in loc_coords: 
    #                 loc_coords[A] = (2 * loc_coords[loc_name][0] - loc_coords[B][0], 2 * loc_coords[loc_name][1] - loc_coords[B][1])
    #             else:
    #                 to_be_calced.append(n)
    #     if len(n) == 4:
    #         x, y = n[1], n[2]
    #         origin = n[3]
    #         if origin in loc_coords:
    #             loc_coords[loc_name] = (loc_coords[origin][0] + x, loc_coords[origin][1] + y)
    #         else:
    #             if loc_name in loc_coords:
    #                 loc_coords[origin] = (loc_coords[loc_name][0] - x, loc_coords[loc_name][1] - y)
    #             else:
    #                 to_be_calced.append(n)

    return loc_coords["SHOVEL"] #, loc_coords["X"]

def create_graph(lines: list[str]):
    graph = dict()
    for line in lines: 
        tokens = line.split()
        loc_name = tokens[0]
        if loc_name not in graph:
            graph[loc_name] = []
        
        if "from" in tokens:
            origin = tokens[4]
            graph[loc_name].append(origin)
            if origin not in graph:
                graph[origin] = []
            graph[origin].append(loc_name)
            
        elif "between" in tokens:
            A, B = tokens[3], tokens[5]
            graph[loc_name].append(A)
            graph[loc_name].append(B)
            if A not in graph:
                graph[A] = []
            if B not in graph:
                graph[B] = []
            graph[A].append(loc_name)
            graph[A].append(B)
            graph[B].append(loc_name)
            graph[B].append(A)

    return graph

def bfs(graph, root):
    visited = {root}
    queue = [root]
    while len(queue) > 0:
        act = queue.pop(0)
        for n in graph[act]:
            if n not in visited:
                visited.add(n)
                queue.append(n)

    return visited

def solve_part_2(lines: list[str]):
    graph = create_graph(lines)
    connected = bfs(graph, "X")

    xs = {name: Int(f"{name}_x") for name in connected}
    ys = {name: Int(f"{name}_y") for name in connected}

    s = Solver()

    for line in lines:
        tokens = line.split()
        loc_name = tokens[0]
        if loc_name in connected:
            if "at" in tokens:
                coords = tokens[3].split(",")
                x, y = int(coords[0]), int(coords[1])
                s.add(xs[loc_name] == x, ys[loc_name] == y)
            elif "from" in tokens:
                coords = tokens[2].split(",")
                x, y = int(coords[0]), int(coords[1])
                origin = tokens[4] 
                s.add(xs[loc_name] == xs[origin] + x, ys[loc_name] == ys[origin] + y)
            elif "between" in tokens:
                A, B = tokens[3], tokens[5]
                s.add(2 * xs[loc_name] == xs[A] + xs[B], 2 * ys[loc_name] == ys[A] + ys[B])

    if s.check() == sat:
        m = s.model()
        return (m[xs["X"]], m[ys["X"]])
    return -1




def read_input(file_name):
    with open(file_name, "r") as file:
        lines = file.readlines()
        return lines

if __name__ == "__main__":
    lines = read_input("input.txt")
    print(solve_part_1(lines))
    print(solve_part_2(lines))