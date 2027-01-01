# 1226. [S/W 문제해결 기본] 7일차 - 미로1
def BFS(start_x, start_y):
    queue = deque([(start_x,start_y)])
    visited = [[False] * 16 for _ in range(16)]
    visited[start_x][start_y] = True

    while queue:
        node_x, node_y = queue.popleft()

        if maze[node_x][node_y] == 3:
            return 1

        for i in range(4):
            movex = node_x + dx[i]
            movey = node_y + dy[i]

            if 0 <= movex < 16 and 0 <= movey < 16:
                if maze[movex][movey] != 1 and not visited[movex][movey]:
                    visited[movex][movey] = True
                    queue.append((movex,movey))

    return 0

from collections import deque

for _ in range(10):
    tc = int(input())
    maze = [list(map(int,input().strip())) for _ in range(16)]

    dx = [-1,1,0,0]
    dy = [0,0,-1,1]

    start_x, start_y = 0, 0
    for x in range(16):
        for y in range(16):
            if maze[x][y] == 2:
                start_x, start_y = x, y
                break
        else:
            continue
        break

    ans = BFS(start_x,start_y)
    print(f'#{tc}',ans)