# 데이터의 삽입과 삭제가 각각 다른 끝에서 이루어지는 자료구조
# 선형 구조, 선입선출(FIFO, First-In First-Out)
from array import array

class Queue():
    '''Queue를 클래스로 구현, 삽입, 삭제, 공백 검사, 첫 번째 데이터 추출, 길이 출력 구현'''

    def __init__(self):
        self._queue = array('d', []) # 정수 외에도 다른 값이 들어가도록

    def enqueue(self, n):
        return self._queue.append(n)

    def dequeue(self):
            try:
                return self._queue.pop(0) # 예외 처리가 불확실함
            except IndexError:
                raise IndexError("queue is empty")

    def isempty(self):
        return not bool(self._queue) # 수정

    def peek(self):
        try:
           return self._queue[0]
        except IndexError:
            raise IndexError("queue is empty")

    def queue_length(self):
        return f'queue\'s length : {len(self._queue)}' # Queue 전체 길이는 len(q)로 나오도록 수정

q = Queue()
print(q.__doc__) # 프로그램 설명

print(q.isempty()) # 큐가 비어있으면 True 반환

q.enqueue(-15)
q.enqueue(0)
q.enqueue(4.7) # 큐에 데이터 삽입(0, 음수, 양수, 유리수의 데이터를 받음)
q.enqueue(10)

print(q.isempty()) # 큐에 데이터가 들어있으면 False 반환
print(q.peek()) # 맨 첫번째 데이터를 추출(큐가 비어있을 시 예외 발생)
print(q.queue_length()) # 큐의 길이를 출력

q.dequeue()
q.dequeue() # 큐에 데이터 추출(비어있는 큐에서 추출을 시도할 시 예외 발생)
q.dequeue()

print(q.peek()) # 맨 첫번째 데이터를 추출(큐가 비어있을 시 예외 발생)
print(q.queue_length()) # 큐의 길이를 출력