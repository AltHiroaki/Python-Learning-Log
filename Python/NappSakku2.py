def dp(products, W):
	N = len(products)
	memo = [[0 for i in range(W + 1)] for i in range(N + 1)]

	for i in range(1, N + 1):
		for s in range(1, W + 1):

			w = products[i - 1][0]
			v = products[i - 1][1]

			########## 未完成 ここから ##########
			# a = i-1番目の品物を選ぶ場合の価値の総和（sの値によって場合分けが必要）
			# b = i-1番目の品物を選ばなかった場合の価値の総和
			########## 未完成 ここまで ##########
			if w > s:
				memo[i][s] = memo[i - 1][s]
			else:
				a = memo[i - 1][s - w] + v
				b = memo[i - 1][s]
				memo[i][s] = max(a, b)

	return (memo[-1][-1])


products = [
	[1, 1.3], [2, 2.1], [1.5, 2.2], [0.5, 3.1], [1, 0.8], [2.5, 0.9], [1, 1.7], [0.5, 1.4], [2, 2.6], [3, 3.9]
]
for p in range(len(products)):
	products[p][0] = int(products[p][0] * 10)
	products[p][1] = int(products[p][1] * 10)
print(products)
W = 7.5
W2 = W * 10
for W2 in range(1, 76):
	print('W: %i %.01f' % (W2, dp(products, W2)))
