"""
[Lv2] 최대공약수와 최소공배수 (유클리드 호제법)
문제: 두 자연수 a, b의 최대공약수(GCD)와 최소공배수(LCM).
접근: gcd(a, b) = gcd(b, a % b), b가 0이면 a. lcm = a * b // gcd.
      (표준 라이브러리 math.gcd로 결과를 확인한다.)
시간복잡도: O(log min(a, b))
"""
import math


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def lcm(a, b):
    return a * b // gcd(a, b)


if __name__ == "__main__":
    assert (gcd(24, 18), lcm(24, 18)) == (6, 72)
    assert (gcd(7, 13), lcm(7, 13)) == (1, 91)
    for a, b in [(100, 75), (1, 1), (270, 192)]:
        assert gcd(a, b) == math.gcd(a, b)
    print("통과")
