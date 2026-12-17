# 4866. [S/W 문제해결 기본] 4일차 - 괄호검사
T = int(input())

for tc in range(1,T+1):
    word = input()
    stack = []
    pair = {')': '(', '}': '{',']': '['}
    ans = 1

    for c in word:
        if c in '({[':
            stack.append(c)

        elif c in ')}]':
            if not stack:
                ans = 0
                break
            
            if stack.pop(-1) != pair[c]:
                ans = 0
                break
    if stack:
        ans = 0

    print(f'#{tc}',ans)