coins = [1, 2, 5, 10]
amount = 10

dp = [0] * (amount + 1)
dp[0] = 1

for coin in coins:
    for i in range(coin, amount + 1):
        dp[i] = dp[i] + dp[i - coin]

print("Number of ways:", dp[amount])