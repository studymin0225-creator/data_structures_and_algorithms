# 데이터의 삽입과 삭제가 각각 다른 끝에서 이루어지는 자료구조
# 선형 구조, 선입선출(FIFO, First-In First-Out)
from array import array

class Queue():
    def __init__(self):
        self._queue = array('i', [])

    def enqueue(self, n):
        return self._queue.append(n)

    def dequeue(self):
            try:
                return self._queue.pop(0)
            except:
                raise IndexError("queue is empty")

    def isempty(self):
        print(bool(self._queue))

    def peek(self):
        try:
            print(self._queue[0])
        except:
            raise IndexError("queue is empty")

    def printqueue(self):
        print(list(self._queue))

q = Queue()

q.isempty() # 큐가 비어있으면 false 반환
q.enqueue(-10)
q.enqueue(0)
q.enqueue(10) # 큐에 데이터 삽입
q.enqueue(20)
q.printqueue()

q.isempty() # 데이터가 들어있으면 True 반환

q.peek() # 맨 앞에 있는 데이터를 반환

q.dequeue() # 큐에서 데이터 추출
q.printqueue()

q.dequeue()
q.dequeue()
q.dequeue() # 비어있는데 추출 시도 시 예외 발생
q.printqueue()