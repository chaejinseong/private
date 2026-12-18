"""
[Lv2] 이진 탐색
문제: 오름차순 정렬된 리스트에서 target의 위치를 찾는다. 없으면 -1.
접근: 가운데 값과 비교해 찾을 범위를 절반씩 줄인다.
시간복잡도: O(log n)
"""


def binary_search(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


if __name__ == "__main__":
    data = [1, 3, 5, 7, 9, 11, 13]
    assert binary_search(data, 7) == 3
    assert binary_search(data, 1) == 0
    assert binary_search(data, 13) == 6
    assert binary_search(data, 4) == -1
    assert binary_search([], 4) == -1
    print("통과")
