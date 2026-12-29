"""
[Lv3] 섬의 개수 (DFS)
문제: 1은 땅, 0은 바다인 격자에서 상하좌우로 이어진 땅 덩어리(섬)의 개수.
접근: 아직 안 본 땅을 만나면 섬 +1, 그 땅에서 DFS로 이어진 땅을 모두 방문 처리한다.
      재귀 깊이 제한을 피하려고 스택으로 구현했다.
시간복잡도: O(N*M)
"""


def count_islands(grid):
    n, m = len(grid), len(grid[0])
    seen = [[False] * m for _ in range(n)]
    count = 0
    for i in range(n):
        for j in range(m):
            if grid[i][j] == 1 and not seen[i][j]:
                count += 1
                seen[i][j] = True
                stack = [(i, j)]
                while stack:
                    r, c = stack.pop()
                    for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                        nr, nc = r + dr, c + dc
                        if 0 <= nr < n and 0 <= nc < m and grid[nr][nc] == 1 and not seen[nr][nc]:
                            seen[nr][nc] = True
                            stack.append((nr, nc))
    return count


if __name__ == "__main__":
    grid = [
        [1, 1, 0, 0, 0],
        [1, 1, 0, 0, 1],
        [0, 0, 1, 0, 1],
        [0, 0, 0, 0, 0],
        [1, 0, 1, 1, 0],
    ]
    assert count_islands(grid) == 5
    assert count_islands([[0]]) == 0
    print("통과")
