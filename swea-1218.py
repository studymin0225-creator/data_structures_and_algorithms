# 1218. [S/W 문제해결 기본] 4일차 - 괄호 짝짓기

for tc in range(1,11):
    N = int(input())
    parentheses = input()
    pair = {')':'(', ']':'[', '}':'{', '>':'<'}

    stack = []
    ans = 1

    for c in parentheses:
        if c in '({[<':
            stack.append(c)

        elif c in ')}]>':
            if not stack:
                ans = 0
                break

            if stack.pop() != pair[c]:
                ans = 0
                break

    if stack:
        ans = 0

    print(f'#{tc}',ans)