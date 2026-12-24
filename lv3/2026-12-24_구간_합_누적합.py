"""
[Lv3] 구간 합 (누적합)
문제: 길이 N 배열과 질의 (i, j) 여러 개가 주어진다. 각 질의마다 i번째부터 j번째까지(1부터, 양끝 포함) 합.
접근: prefix[k] = 앞에서 k개의 합을 미리 만들면 구간 합은 prefix[j] - prefix[i-1].
      질의마다 더하면 O(N*Q), 누적합이면 O(N + Q).
시간복잡도: O(N + Q)
"""


def range_sums(nums, queries):
    prefix = [0]
    for x in nums:
        prefix.append(prefix[-1] + x)
    return [prefix[j] - prefix[i - 1] for i, j in queries]


if __name__ == "__main__":
    assert range_sums([5, 4, 3, 2, 1], [(1, 3), (2, 4), (5, 5)]) == [12, 9, 1]
    assert range_sums([-1, 2, -3], [(1, 3)]) == [-2]
    print("통과")
