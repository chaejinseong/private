"""
[Lv4] 동전 교환 최소 개수 (DP)
문제: 동전 종류 coins로 amount를 만드는 최소 동전 개수. 만들 수 없으면 -1.
      같은 동전은 여러 번 써도 된다.
접근: dp[x] = x원을 만드는 최소 개수. dp[x] = min(dp[x - c] + 1).
      큰 동전부터 고르는 그리디는 [1, 3, 4]로 6원(4+1+1 vs 3+3)처럼 틀릴 수 있다.
시간복잡도: O(amount * len(coins))
"""


def min_coins(coins, amount):
    INF = float("inf")
    dp = [0] + [INF] * amount
    for x in range(1, amount + 1):
        for c in coins:
            if c <= x and dp[x - c] + 1 < dp[x]:
                dp[x] = dp[x - c] + 1
    return dp[amount] if dp[amount] != INF else -1


if __name__ == "__main__":
    assert min_coins([1, 3, 4], 6) == 2
    assert min_coins([1, 5, 10, 50, 100, 500], 4790) == 16
    assert min_coins([2], 3) == -1
    assert min_coins([7], 0) == 0
    print("통과")
