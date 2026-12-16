# 데이터를 차곡차곡 쌓아 올려 저장하는 형태의 자료구조
# 선형 구조, 후입선출(LIFO, Last-In First-Out)
from array import array

class Stack():
    def __init__(self):
        self._stack = array('d', [])

    def __len__(self):
        return len(self._stack)

    def push(self,n):
        self._stack.append(n)

    def pop(self):
        try:
            self._stack.pop(-1)
        except IndexError:
            raise IndexError('stack is empty')

    def peek(self):
        try:
            return self._stack[-1]
        except IndexError:
            raise IndexError('stack is empty')

s = Stack()

print(len(s)) # 스택이 비어있으면 0 반환

s.push(-5)
s.push(0)
s.push(15) # 스택 데이터 삽입(0, 양수, 음수, 소수 포함 가능)
s.push(3.4)

print(len(s)) # 스택의 데이터 길이를 반환
print(s.peek()) # 스택의 가장 위에 있는 데이터를 반환

s.pop() # 스택 데이터 추출(비어있는 스택 추출 시도 시 예외 발생)
s.pop()

print(len(s))
print(s.peek())