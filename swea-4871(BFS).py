# 4871. [S/W 문제해결 기본] 4일차 - 그래프 경로
def BFS(node):
    queue = [node]
    visited = [False] * (V + 1)
    visited[node] = True

    while queue:
        node = queue.pop(0)

        if node == G:
            return True

        for next in graph[node]:
            if not visited[next]:
                visited[next] = True
                queue.append(next)

    return False

T = int(input())

for tc in range(1, T + 1):
    V, E = map(int,input().split())
    graph = [[] for _ in range(V + 1)]

    for _ in range(E):
        node1, node2 = map(int,input().split())
        graph[node1].append(node2)

    S, G = map(int,input().split())

    ans = 1 if BFS(S) else 0
    print(f'#{tc}',ans)