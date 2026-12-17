# 4873. [S/W 문제해결 기본] 4일차 - 반복문자 지우기
T = int(input())

for tc in range(1, T + 1):
    word = input()
    stack = []

    for c in word:
        if stack and stack[-1] == c:
            stack.pop()
        else:
            stack.append(c)

    print(f'#{tc}',len(stack))