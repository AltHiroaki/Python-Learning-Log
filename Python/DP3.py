def dp(numbers, W):
	N = len(numbers)
	memo = [[0 for i in range(W + 1)] for i in range(N + 1)]

	for i in range(1, N + 1):
		print(memo)
		for s in range(1, W + 1):
			w = numbers[i - 1]

			if w > s:
				memo[i][s] = memo[i - 1][s]
			else:
				a = memo[i - 1][s]
				b = memo[i - 1][s - w] + w
				c = memo[i][s - w] + w
				memo[i][s] = max(a, b, c)

	if memo[-1][-1] == W:
		return 'Yes'
	else:
		return 'No'


numbers = [4, 5, 7, 11, 13, 16]
for W in range(1, 100):
	print('W: %i\t%s' % (W, dp(numbers, W)))
