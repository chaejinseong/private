"""
[Lv1] 짝수·홀수 개수와 합
문제: 정수 리스트에서 짝수의 개수와 합, 홀수의 개수와 합을 구한다.
접근: 한 번 돌면서 n % 2로 나눈다. 파이썬에서 음수 % 2도 0 또는 1이라 그대로 쓸 수 있다.
시간복잡도: O(n)
"""


def even_odd(nums):
    even_cnt = even_sum = odd_cnt = odd_sum = 0
    for n in nums:
        if n % 2 == 0:
            even_cnt += 1
            even_sum += n
        else:
            odd_cnt += 1
            odd_sum += n
    return (even_cnt, even_sum), (odd_cnt, odd_sum)


if __name__ == "__main__":
    assert even_odd([1, 2, 3, 4, 5]) == ((2, 6), (3, 9))
    assert even_odd([-3, -2]) == ((1, -2), (1, -3))
    assert even_odd([]) == ((0, 0), (0, 0))
    print("통과")
