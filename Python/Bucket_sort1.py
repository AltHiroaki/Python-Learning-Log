# ソート対象の整数のリストをランダムに生成．最大値は99に設定．
import random

numbers = [random.randint(0, 99) for i in range(50)]
print(numbers)

# バケットソートを実行する部分を完成させてください．バケットの名前をTにしてください．
T = [[] for i in range(100)]  # T=[[] for i in range(100)]じゃなくて...?
for i in range(50):
	number_index = numbers[i]
	T[number_index].append(number_index)
print(T)

# 並べ替えたものを表示
for i in range(100):
	for j in range(len(T[i])):
		print(i)
