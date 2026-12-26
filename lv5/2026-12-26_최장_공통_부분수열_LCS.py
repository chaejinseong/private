"""
[Lv5] 최장 공통 부분 수열 (LCS) + 실제 수열 복원
문제: 두 문자열 a, b의 공통 부분 수열 중 가장 긴 것의 길이와 그 수열 하나를 구한다.
접근: dp[i][j] = a[:i]와 b[:j]의 LCS 길이.
      a[i-1] == b[j-1]이면 dp[i-1][j-1] + 1, 아니면 max(dp[i-1][j], dp[i][j-1]).
      표의 끝에서 거꾸로 따라가며 같은 글자를 모으면 수열이 복원된다.
시간복잡도: O(len(a) * len(b))
"""


def lcs(a, b):
    n, m = len(a), len(b)
    dp = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    out, i, j = [], n, m
    while i and j:
        if a[i - 1] == b[j - 1]:
            out.append(a[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] >= dp[i][j - 1]:
            i -= 1
        else:
            j -= 1
    return dp[n][m], "".join(reversed(out))


if __name__ == "__main__":
    length, seq = lcs("ACAYKP", "CAPCAK")
    assert length == 4 and len(seq) == 4
    assert lcs("ABC", "DEF") == (0, "")
    assert lcs("ABCBDAB", "BDCABA")[0] == 4
    print("통과")
