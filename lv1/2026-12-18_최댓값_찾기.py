"""
[Lv1] 최댓값 찾기
문제: 정수 리스트에서 가장 큰 값과 그 위치(0부터)를 구한다. max() 없이 풀어본다.
접근: 첫 값을 최댓값으로 두고, 한 칸씩 보면서 더 큰 값이 나오면 바꾼다.
시간복잡도: O(n)
"""


def find_max(nums):
    best, idx = nums[0], 0
    for i, n in enumerate(nums):
        if n > best:
            best, idx = n, i
    return best, idx


if __name__ == "__main__":
    assert find_max([3, 29, 38, 12, 57, 74, 40, 85, 61]) == (85, 7)
    assert find_max([-5, -2, -9]) == (-2, 1)
    assert find_max([7]) == (7, 0)
    print("통과")
