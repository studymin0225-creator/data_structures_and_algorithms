# 5097. [S/W 문제해결 기본] 6일차 - 회전
from collections import deque

T = int(input())

for tc in range(1, T + 1):
    N, M = map(int,input().split())
    queue = deque(map(int,input().split()))

    for _ in range(M):
        popnumber = queue.popleft()
        queue.append(popnumber)

    print(f'#{tc}' ,queue[0])