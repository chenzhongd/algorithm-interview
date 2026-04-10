"""0/1 Knapsack - 一维 DP 写法"""

from typing import List


def knapsack_01(capacity: int, weights: List[int], values: List[int]) -> int:
    """返回不超过容量时的最大价值。

    时间复杂度: O(n * capacity)
    空间复杂度: O(capacity)
    """
    n = len(weights)
    dp = [0] * (capacity + 1)

    for i in range(n):
        w, v = weights[i], values[i]
        for c in range(capacity, w - 1, -1):
            dp[c] = max(dp[c], dp[c - w] + v)

    return dp[capacity]


if __name__ == "__main__":
    assert knapsack_01(4, [1, 3, 4], [15, 20, 30]) == 35
    print("knapsack_01 passed")
