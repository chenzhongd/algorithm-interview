"""Backtracking Template.

通用回溯模板：路径 path + 选择列表 + 结束条件。
"""

from typing import List


def subsets(nums: List[int]) -> List[List[int]]:
    """返回所有子集。时间复杂度 O(n*2^n)。"""
    ans: List[List[int]] = []
    path: List[int] = []

    def dfs(index: int) -> None:
        ans.append(path.copy())
        for i in range(index, len(nums)):
            path.append(nums[i])
            dfs(i + 1)
            path.pop()

    dfs(0)
    return ans
