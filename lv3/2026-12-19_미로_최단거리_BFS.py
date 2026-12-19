"""
[Lv3] 미로 최단거리 (BFS)
문제: 1은 길, 0은 벽인 N x M 미로에서 (0,0)부터 (N-1,M-1)까지 지나는 칸 수의 최솟값.
      시작과 도착 칸도 센다. 도착할 수 없으면 -1.
접근: 가중치 없는 그래프의 최단거리는 BFS. 처음 도착한 순간이 최단거리다.
시간복잡도: O(N*M)
"""
from collections import deque


def shortest_path(maze):
    n, m = len(maze), len(maze[0])
    if maze[0][0] == 0:
        return -1
    dist = [[0] * m for _ in range(n)]
    dist[0][0] = 1
    q = deque([(0, 0)])
    while q:
        r, c = q.popleft()
        if (r, c) == (n - 1, m - 1):
            return dist[r][c]
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < m and maze[nr][nc] == 1 and dist[nr][nc] == 0:
                dist[nr][nc] = dist[r][c] + 1
                q.append((nr, nc))
    return -1


if __name__ == "__main__":
    maze = [
        [1, 0, 1, 1, 1, 1],
        [1, 0, 1, 0, 1, 0],
        [1, 0, 1, 0, 1, 1],
        [1, 1, 1, 0, 1, 1],
    ]
    assert shortest_path(maze) == 15
    assert shortest_path([[1, 0], [0, 1]]) == -1
    assert shortest_path([[1]]) == 1
    print("통과")
