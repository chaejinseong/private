"""
[Lv4] 0/1 배낭 문제 (DP)
문제: 무게 w, 가치 v인 물건들 중 일부를 골라 배낭 용량 K 이하로 담을 때 가치 합의 최댓값.
      물건은 각각 한 번만 고를 수 있다.
접근: dp[c] = 용량 c일 때 최대 가치. 물건마다 c를 큰 쪽에서 작은 쪽으로 갱신해야
      같은 물건을 두 번 담지 않는다. dp[c] = max(dp[c], dp[c - w] + v)
시간복잡도: O(물건 수 * K)
"""


def knapsack(items, K):
    dp = [0] * (K + 1)
    for w, v in items:
        for c in range(K, w - 1, -1):
            dp[c] = max(dp[c], dp[c - w] + v)
    return dp[K]


if __name__ == "__main__":
    assert knapsack([(6, 13), (4, 8), (3, 6), (5, 12)], 7) == 14
    assert knapsack([(5, 10)], 4) == 0
    assert knapsack([], 10) == 0
    print("통과")
