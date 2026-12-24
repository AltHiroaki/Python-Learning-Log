def dp(numbers, W):
	N = len(numbers)
	memo = [[0 for i in range(W + 1)] for i in range(N + 1)]

	for i in range(1, N + 1):
		print(memo)
		for s in range(1, W + 1):
			w = numbers[i - 1]

			if w == 0 or w > s:  # 0 は合計を変えないので飛ばす
				memo[i][s] = memo[i - 1][s]
			else:
				highest = 0
				a = memo[i - 1][s]
				b = memo[i - 1][s - w] + w
				# 同じ荷物を k 個使う場合（k * w が s を超えない範囲）
				for k in range(1, s // w + 1):
					c = memo[i - 1][s - k * w] + w * k
					if c > highest:
						highest = c
				memo[i][s] = max(a, b, highest)

	if memo[-1][-1] == W:
		return 'Yes'
	else:
		return 'No'


numbers = [4, 5, 7, 11, 13, 16]
for W in range(1, 21):
	print('W: %i\t%s' % (W, dp(numbers, W)))
