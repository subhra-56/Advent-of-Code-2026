from pathlib import Path
from collections import defaultdict, deque
import math

def solve():
    adj = defaultdict(list)
    input_path = Path(__file__).with_name("input.txt")
    with input_path.open("r", encoding = "utf-8") as f:
        for line in f.read().strip().split():
            key = int(line.split('-')[0])
            value = [int(x) for x in line.split('-')[1].split(',')]
            adj[key].extend(value)
            for v in value:
                adj[v].append(key)

    # PART - I

    corners = []
    n = int(math.sqrt(len(adj)))
    for k, v in adj.items():
        if len(v) == 2:
            corners.append(k)

    def bfs(start):
        q = deque([start])
        visited = {start}
        step = 0

        while q:
            for _ in range(len(q)):
                u = q.popleft()
                for v in adj[u]:
                    if v not in visited:
                        visited.add(v)
                        q.append(v)
            step += 1
            if step == n - 1:
                return set(q)

    st1 = bfs(corners[0])
    st2 = bfs(corners[1])
    st3 = bfs(corners[2])
    st4 = bfs(corners[3])

    ans = (st1 & st2 & st3 & st4).pop()

    print(ans)

    # PART - II

    def bfs_dist(start):
        dist = {start: 0}
        q = deque([start])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if v not in dist:
                    dist[v] = dist[u] + 1
                    q.append(v)
        return dist

    d0 = bfs_dist(corners[0])
    adj_corner = next(c for c in corners if d0[c] == n - 1)
    d1 = bfs_dist(adj_corner)

    def local_pos(node):
        r = (d0[node] + d1[node] - (n - 1)) // 2
        c = (d0[node] - d1[node] + (n - 1)) // 2
        return r, c

    p1, p2, p3, pt = local_pos(1), local_pos(2), local_pos(3), local_pos(2026)

    symmetries = [(sx, sy, swap) for sx in (1, -1) for sy in (1, -1) for swap in (False, True)]
    for sx, sy, swap in symmetries:
        def orient(p):
            r, c = p
            return (sx * c, sy * r) if swap else (sx * r, sy * c)

        x1, y1 = orient(p1)
        x2, y2 = orient(p2)
        x3, y3 = orient(p3)
        if (x2 - x1, y2 - y1) == (29 - 47, 59 - 30) and (x3 - x1, y3 - y1) == (56 - 47, 35 - 30):
            dx, dy = 47 - x1, 30 - y1
            xt, yt = orient(pt)
            print(f"{xt + dx},{yt + dy}")
            break

def main():
    solve()

if __name__ == "__main__":
    main()