"""
[Lv2] 소수 찾기 (에라토스테네스의 체)
문제: 2 이상 n 이하의 소수를 모두 구한다.
접근: 2부터 차례로, 아직 지워지지 않은 수의 배수를 모두 지운다.
      p*p부터 지우면 되고, p*p > n이면 멈춘다.
시간복잡도: O(n log log n)
"""


def primes_up_to(n):
    if n < 2:
        return []
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False
    p = 2
    while p * p <= n:
        if is_prime[p]:
            for k in range(p * p, n + 1, p):
                is_prime[k] = False
        p += 1
    return [i for i, ok in enumerate(is_prime) if ok]


if __name__ == "__main__":
    assert primes_up_to(30) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    assert primes_up_to(1) == []
    assert len(primes_up_to(1000)) == 168
    print("통과")
