"""
[Lv4] 가장 긴 증가하는 부분 수열 (LIS)
문제: 수열에서 순서를 지키며 골라 만든, 값이 엄격히 증가하는 부분 수열의 최대 길이.
접근: tails[k] = 길이 k+1인 증가 수열의 끝값 중 가장 작은 값.
      새 값 x가 들어올 때마다 이분 탐색으로 x 이상인 첫 자리를 x로 바꾼다(없으면 뒤에 붙인다).
      tails의 길이가 답이다. 단순 DP는 O(n^2).
시간복잡도: O(n log n)
"""
from bisect import bisect_left


def lis_length(nums):
    tails = []
    for x in nums:
        k = bisect_left(tails, x)
        if k == len(tails):
            tails.append(x)
        else:
            tails[k] = x
    return len(tails)


if __name__ == "__main__":
    assert lis_length([10, 20, 10, 30, 20, 50]) == 4
    assert lis_length([10, 9, 2, 5, 3, 7, 101, 18]) == 4
    assert lis_length([7, 7, 7]) == 1
    assert lis_length([]) == 0
    print("통과")
