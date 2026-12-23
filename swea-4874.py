# 4874. [S/W 문제해결 기본] 5일차 - Forth
T = int(input())

for tc in range(1, T + 1):
    forth = input().split()
    stack = []
    ans = ''

    for c in forth:
        if c == '.':
            if len(stack) == 1:
                ans = stack.pop()
            else:
                ans = 'error'
            break
        elif c in ['+','-','*','/']:
            if len(stack) < 2:
                ans = 'error'
                break
            b = stack.pop()
            a = stack.pop()
            if c == '+':
                stack.append(a + b)
            elif c == '-':
                stack.append(a - b)
            elif c == '*':
                stack.append(a * b)
            elif c == '/':
                stack.append(a // b)
        else:
            stack.append(int(c))
    else:
        ans = 'error'
    print(f'#{tc}',ans)