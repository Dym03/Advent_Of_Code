#!/usr/bin/env python3

import sys
from collections import defaultdict, deque
from time import time

ts = time()

nodes = set()
connections = defaultdict(list)

for line in sys.stdin.read().strip().splitlines():
    l, r = line.split(':')
    r = r.strip().split()
    nodes.add(l)
    for c in r:
        connections[l].append(c)
        nodes.add(c)
for n in nodes: connections.setdefault(n, [])

in_d = {node: 0 for node in nodes}
for node in nodes:
    for connection in connections[node]:
        in_d[connection] += 1

q = deque([node for node in nodes if in_d[node] == 0])
ordered = []
while q:
    node = q.popleft()
    ordered.append(node)
    for connection in connections[node]:
        in_d[connection] -= 1
        if in_d[connection] == 0:
            q.append(connection)

assert len(ordered) == len(nodes)

def paths(start):
    ways = {node: 0 for node in nodes}
    ways[start] = 1
    for node in ordered:
        for connection in connections[node]:
            ways[connection] += ways[node]
    return ways

ways_out = {node: 0 for node in nodes}
ways_out["out"] = 1
for node in reversed(ordered):
    for connection in connections[node]:
        ways_out[node] += ways_out[connection]

from_svr = paths("svr")
from_dac = paths("dac")
from_fft = paths("fft")

ways_s_d_f_o = from_svr["dac"] * from_dac["fft"] * ways_out["fft"]
ways_s_f_d_o = from_svr["fft"] * from_fft["dac"] * ways_out["dac"]

print(ways_s_d_f_o + ways_s_f_d_o)

print(f"runtime: {time() - ts:.4f}s")
