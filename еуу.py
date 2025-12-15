import time

def lcs_td(text1, text2, i=None, j=None, memo=None):
    if i is None:
        i, j = len(text1), len(text2)
        memo = [[-1] * (j + 1) for _ in range(i + 1)]

    if i == 0 or j == 0:
        return 0

    if memo[i][j] != -1:
        return memo[i][j]

    if text1[i - 1] == text2[j - 1]:
        memo[i][j] = lcs_td(text1, text2, i - 1, j - 1, memo) + 1
    else:
        memo[i][j] = max(lcs_td(text1, text2, i - 1, j, memo),
                         lcs_td(text1, text2, i, j - 1, memo))
    return memo[i][j]

def lcs_bu(text1, text2):
    m, n = len(text1), len(text2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i - 1] == text2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

    return dp[m][n]

text1 = "AGGTAB" * 8
text2 = "GXTXAYB" * 8
print(f"Строка 1: {text1[:20]} (длина: {len(text1)})")
print(f"Строка 2: {text2[:20]} (длина: {len(text2)})")
print()

start = time.perf_counter()
result_td = lcs_td(text1, text2)
time_td = time.perf_counter() - start
print(f"Top-Down:   LCS = {result_td}", end=" ")
print(f"({time_td:.6f} сек)")

# Bottom-Up
start = time.perf_counter()
result_bu = lcs_bu(text1, text2)
time_bu = time.perf_counter() - start
print(f"Bottom-Up:  LCS = {result_bu}", end=" ")
print(f"({time_bu:.6f} сек)")

print(f"\nУскорение: {time_td / time_bu:.1f} раз")
