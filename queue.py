# 데이터의 삽입과 삭제가 각각 다른 끝에서 이루어지는 자료구조
# 선형 구조, 선입선출(FIFO, First-In First-Out)
from array import array

class Queue():
    '''Queue를 클래스로 구현, 삽입, 삭제, 공백 검사, 첫 번째 데이터 추출, 길이 출력 구현'''

    def __init__(self):
        self._queue = array('d', [])

    def __bool__(self):
        return len(self._queue) > 0 # 매직 메서드로 구현할 수 있는 기능들은 매직 메서드 사용

    def __len__(self):
        return len(self._queue)

    def enqueue(self, n):
        return self._queue.append(n)

    def dequeue(self):
            try:
                return self._queue.pop(0) # 예외 처리가 불확실함
            except IndexError:
                raise IndexError("queue is empty")

    def peek(self):
        try:
           return self._queue[0]
        except IndexError:
            raise IndexError("queue is empty")
            

q = Queue()

print(bool(q)) # 큐가 비어있으면 False 반환

q.enqueue(10)
q.enqueue(0)
q.enqueue(-10) # 큐 데이터 삽입 0, 음수, 양수, 소수 포함 가능
q.enqueue(4.6)

print(len(q)) # 큐의 길이반환
print(bool(q)) # 큐가 비어있지 않으면 True 반환
print(q.peek()) # 큐의 맨 앞에 있는 데이터 반환

q.dequeue()
q.dequeue() # 큐 데이터 추출 비어있는데 추출 시도 시, 예외 발생
q.dequeue()

print(len(q))
print(bool(q))

q.dequeue()

print(len(q))
print(bool(q))