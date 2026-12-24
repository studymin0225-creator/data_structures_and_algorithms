# 4875. [S/W 문제해결 기본] 5일차 - 미로
def Maze(N, grid):
    start_x, start_y = None, None
    for x in range(N):
        for y in range(N):
            if grid[x][y] == 2:
                start_x, start_y = x, y
                break
        if start_x != None:
            break

    stack = [(start_x,start_y)]
    visited = [[False] * N for _ in range(N)]
    visited[start_x][start_y] = True

    while stack:
        x, y = stack.pop()
        
        for move in range(4):
            move_x = x + x_axis[move]
            move_y = y + y_axis[move]

            if 0 <= move_x < N and 0 <= move_y < N and not visited[move_x][move_y]:
                if grid[move_x][move_y] == 3:
                    return 1
                elif grid[move_x][move_y] == 0:
                    visited[move_x][move_y] = True
                    stack.append((move_x,move_y))

    return 0

T = int(input())

for tc in range(1, T + 1):
    x_axis = [-1,1,0,0]
    y_axis = [0,0,-1,1]
    N = int(input())
    grid = [list(map(int,input())) for _ in range(N)]
    
    result = Maze(N,grid)
    print(f'#{tc}',result)