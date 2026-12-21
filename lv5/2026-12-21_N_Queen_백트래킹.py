"""
[Lv5] N-Queen (백트래킹)
문제: N x N 체스판에 퀸 N개를 서로 공격하지 못하게 놓는 경우의 수.
접근: 한 행에 퀸 하나씩 놓는다. 열, 두 대각선(r+c, r-c)을 집합으로 기억해
      이미 막힌 칸은 건너뛰고(가지치기), 다 놓으면 1을 센다.
시간복잡도: 최악 O(N!) 이지만 가지치기로 훨씬 적게 탐색한다.
"""


def n_queens(n):
    cols, diag1, diag2 = set(), set(), set()

    def place(r):
        if r == n:
            return 1
        count = 0
        for c in range(n):
            if c in cols or r + c in diag1 or r - c in diag2:
                continue
            cols.add(c); diag1.add(r + c); diag2.add(r - c)
            count += place(r + 1)
            cols.remove(c); diag1.remove(r + c); diag2.remove(r - c)
        return count

    return place(0)


if __name__ == "__main__":
    assert n_queens(1) == 1
    assert n_queens(2) == 0
    assert n_queens(4) == 2
    assert n_queens(8) == 92
    print("통과")
