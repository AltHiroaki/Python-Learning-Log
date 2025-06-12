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
        if tail-head<5:
            print("5行すら無理やん")
            return
        count=head-tail+5
        print(queue[head-count:tail])
    if head > tail:
        if (len(queue)-head)+tail<5:
            print("5行すら無理やん")
            return
        if tail<5:
            count=5-tail
            print(queue[head+count:len(queue)])
            print(queue[0:tail])
            return
        count=tail-5
        print(queue[head:len(queue)])
        print(queue[count:tail])

queue = [0 for i in range(10)]
head = 0
tail = 0 #最後の5行を表示させたい

while True:
    x = input()
    if x == 'end':
        break
    push(x)

show()