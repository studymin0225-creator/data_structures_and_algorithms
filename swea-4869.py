# 4869. [S/W 문제해결 기본] 4일차 - 종이붙이기
def paperpaste(n):
    if n == 1:
        return 1
    elif n == 2:
        return 3
    else:
        return paperpaste(n - 1) + 2 * paperpaste(n - 2)

T = int(input())

for tc in range(1, T + 1):
    N = int(input())
    ans = paperpaste(N // 10)

    print(f'#{tc}', ans)