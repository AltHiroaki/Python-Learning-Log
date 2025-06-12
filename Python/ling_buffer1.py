def isEmpty():
    if head == tail:
        print('キューは空やで！')
        return True
    return False

def push(x):
    global tail
    next_tail = (tail + 1) % len(queue)
    if next_tail==head:
        print('満杯じゃない？')
        return
    queue[tail] = x
    tail=next_tail
    if tail==len(queue):
        tail=0

def pop():
    global head

    if isEmpty():
        return
    head_val=queue[head]
    head+=1
    if head==len(queue):
        tmp=queue[head-1]
        head=0
        return tmp

    return head_val

def show():
    if head < tail:
        print(queue[head:tail])
    if head > tail:
        print(queue[head:len(queue)])
        print(queue[0:tail])

# テストコード

queue = [0 for i in range(8)]
head = 0
tail = 0

push(1)
push(1)
push(2)
push(3)
push(5)
push(8)
push(13)
for i in range(5): pop()
show()
push(21)
push(34)
push(55)
for i in range(4): pop()
show()
for i in range(2): pop()
show()
for i in range(8): push(i)
show()
push(7)