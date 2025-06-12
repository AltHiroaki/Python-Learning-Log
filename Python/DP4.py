def dp(numbers, W):  # おそらく一つの文字しかつかえない
	dp = [0 for i in range(0, len(numbers))]
	dp[0] = 0
	c = 0
	for i in range(1, len(numbers) + 1):
		a = dp[i - 1]
		b = dp[i - 1] + numbers[i - 1]
		k = 0
		while dp[i - 1] * (k + 1) > W:
			c = dp[i - 1] * (k)
			k += 1
			if dp[i - 1] * k == W:
				return True
			if dp[i - 1] * k + numbers[i - 1] > W:
				return True
		if a == W or b == W or c == W:
			return True
	return False


numbers = [4, 5, 7, 11, 13, 16]
for W in range(1, 100):
	print('W: %i\t%s' % (W, dp(numbers, W)))
