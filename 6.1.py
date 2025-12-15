import time

def fib_td(n, memo={}):
    if n <= 1: return n
    if n in memo: return memo[n]
    memo[n] = fib_td(n - 1) + fib_td(n - 2)
    return memo[n]

def fib_bu(n):
    if n <= 1: return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

def coin_td(coins, amount, memo={}):
    if amount == 0: return 0
    if amount < 0: return float('inf')
    if amount in memo: return memo[amount]

    best = float('inf')
    for c in coins:
        best = min(best, coin_td(coins, amount - c) + 1)

    memo[amount] = best
    return best

def coin_bu(coins, amount):
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a:
                dp[a] = min(dp[a], dp[a - c] + 1)
    return dp[amount] if dp[amount] != float('inf') else -1

print("Фибоначчи F(30):")
start = time.time()
print(f"Top-Down: {fib_td(30)}", end=" ")
print(f"({time.time() - start:.4f} сек)")

start = time.time()
print(f"Bottom-Up: {fib_bu(30)}", end=" ")
print(f"({time.time() - start:.4f} сек)")