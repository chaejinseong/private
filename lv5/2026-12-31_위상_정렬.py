"""
[Lv5] 위상 정렬 (작업 순서 정하기)
문제: 작업 1..n과 "a를 끝내야 b를 할 수 있다"는 조건 목록이 있다.
      조건을 모두 지키는 작업 순서 하나를 구한다. 순환이 있어 불가능하면 None.
      가능한 순서가 여러 개면 번호가 작은 작업을 먼저 한다.
접근: 들어오는 간선 수(진입 차수)가 0인 작업부터 꺼낸다(Kahn 알고리즘).
      작은 번호 우선이라 힙을 쓴다. 다 꺼내지 못하면 순환이 있다.
시간복잡도: O((n + m) log n)
"""
import heapq


def topo_sort(n, edges):
    graph = [[] for _ in range(n + 1)]
    indeg = [0] * (n + 1)
    for a, b in edges:
        graph[a].append(b)
        indeg[b] += 1
    heap = [i for i in range(1, n + 1) if indeg[i] == 0]
    heapq.heapify(heap)
    order = []
    while heap:
        x = heapq.heappop(heap)
        order.append(x)
        for y in graph[x]:
            indeg[y] -= 1
            if indeg[y] == 0:
                heapq.heappush(heap, y)
    return order if len(order) == n else None


if __name__ == "__main__":
    assert topo_sort(4, [(4, 2), (3, 1)]) == [3, 1, 4, 2]
    assert topo_sort(3, [(1, 2), (2, 3), (3, 1)]) is None
    assert topo_sort(3, []) == [1, 2, 3]
    print("통과")
