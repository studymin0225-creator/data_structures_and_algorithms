# baekjoon_1021 회전하는 큐
from collections import deque
import sys
input = sys.stdin.readline

N, M = map(int,input().split())
targets = list(map(int,input().split()))

queue = deque(range(1,N + 1))
ans = 0
for x in targets:
    left = queue.index(x)
    if left <= len(queue) // 2:
        queue.rotate(-left)
        ans += left
    else:
        right = len(queue) - left
        queue.rotate(right)
        ans += right

    queue.popleft()

print(ans)