def isEmpty():
	if head == tail:
		print('キューは空やで！')
		return True
	return False


def push(x):
	global tail
	next_tail = (tail + 1) % len(queue)
	if next_tail == head:
		pop()  # 満杯なら一番古い行を捨てる
	queue[tail] = x
	tail = next_tail
	if tail == len(queue):
		tail = 0


def pop():
	global head

	if isEmpty():
		return
	head_val = queue[head]
	head += 1
	if head == len(queue):
		tmp = queue[head - 1]
		head = 0
		return tmp

	return head_val


def show():
	count = (tail - head) % len(queue)
	if count < 5:
		print("5行すら無理やん")
		return
	for i in range(count - 5, count):
		print(queue[(head + i) % len(queue)])


queue = [0 for i in range(10)]
head = 0
tail = 0  # 最後の5行を表示させたい

while True:
	x = input()
	if x == 'end':
		break
	push(x)

show()
