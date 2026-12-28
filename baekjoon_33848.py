# baekjoon_33848 퍼시스턴트 스택
import sys
input = sys.stdin.readline

def push(n):
    stack.append(n)
    copy_stack.append(0)

def pop():
    popdata = stack.pop()
    copy_stack.append(popdata)

def cancel(j):
    for d in range(j):
        val = copy_stack.pop()
        if val == 0:
            stack.pop()
        else:
            stack.append(val)

def leng():
    print(len(stack))

def peek():
    if len(stack) == 0:
        print(-1)
    else:
        print(stack[-1])

stack = []
copy_stack = []

for _ in range(int(input())):
    lst = list(map(int,input().split()))

    if lst[0] == 1:
        push(lst[1])
    elif lst[0] == 2:
        pop()
    elif lst[0] == 3:
        cancel(lst[1])
    elif lst[0] == 4:
        leng()
    elif lst[0] == 5:
        peek()