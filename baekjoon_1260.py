# baekjoon_1260 DFS와 BFS
def DFS(start):
    visited_dfs = [False] * (N + 1)
    stack = [start]
    ans1 = []

    while stack:
        dfs_node = stack.pop()
        if visited_dfs[dfs_node]:
            continue
        visited_dfs[dfs_node] = True
        ans1.append(dfs_node)

        for next in reversed(grid[dfs_node]):
            if not visited_dfs[next]:
                stack.append(next)

    return ans1

def BFS(start):
    visited_bfs = [False] * (N + 1)
    queue = deque([start])
    visited_bfs[start] = True
    ans2 = []

    while queue:
        bfs_node = queue.popleft()
        ans2.append(bfs_node)

        for next in grid[bfs_node]:
            if not visited_bfs[next]:
                visited_bfs[next] = True
                queue.append(next)

    return ans2


import sys
from collections import deque
input = sys.stdin.readline

N, M, V = map(int,input().split())
grid = [[] for _ in range(N + 1)]

for _ in range(M):
    A, B = map(int,input().split())
    grid[A].append(B)
    grid[B].append(A)

for sort_grid in grid:
    sort_grid.sort()

print(*DFS(V))
print(*BFS(V))