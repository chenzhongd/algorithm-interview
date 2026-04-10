"""LeetCode 1. Two Sum

给定整数数组 nums 和整数 target，返回两数之和为 target 的下标。
"""

from typing import Dict, List


def two_sum(nums: List[int], target: int) -> List[int]:
    """哈希表一次遍历。

    时间复杂度: O(n)
    空间复杂度: O(n)
    """
    index_map: Dict[int, int] = {}
    for i, x in enumerate(nums):
        need = target - x
        if need in index_map:
            return [index_map[need], i]
        index_map[x] = i
    return []


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    print("two_sum passed")
