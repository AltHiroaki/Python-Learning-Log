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
				memo[i][s] = max(a, b)

	if memo[-1][-1] == W:
		return 'Yes'
	else:
		return 'No'


numbers = [139, 136, 113, 139, 113, 142, 118, 100, 119, 117, 139, 107, 127, 129, 110, 108, 129, 111, 117, 144, 101, 121,
           104, 124, 127, 123, 140, 147, 116, 147, 114, 109, 112, 145, 137, 104, 123, 130, 133, 122, 135, 116, 112, 107,
           141, 112, 140, 134, 123, 104]
print('W: %i\t%s' % (6000, dp(numbers, 6000)))
