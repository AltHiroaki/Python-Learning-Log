def isEmpty():
    if cur == 0:
        print('スタックは空です！')
        return True
    return False

def push(x):
    global cur
    if cur == len(stack):
        print('これ以上要素を追加できません！')
        return
    stack[cur] = x
    cur += 1

def pop():
    global cur
    if isEmpty():
        return
    cur -= 1
    return stack[cur]

def show():
    print(stack[:cur])
q = '(()(())())(()())'
# q = '())'
# q = '((())'

stack = [0 for i in range(100)]
cur = 0
tmp=[]
count=0
flag = True

for i in range(len(q)):
    if q[i] == '(':
        print(count+1)
        print("番目の(です")
        count+=1
        push(0)
    else:
        if  isEmpty():
            flag = False
            break
        print(count)
        print("番目の)です")
        count -= 1
        a = pop()


if stack[0] != 0:
    flag = False

# 括弧列が整合しているか判定
if flag:
    print('括弧列は整合しています．')
else:
    print('括弧列は整合していません！')