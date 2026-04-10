"""Binary Search Templates.

面试常用二分模板：
1) 查找精确值
2) lower_bound（第一个 >= target）
3) upper_bound（第一个 > target）
"""

from typing import List


def binary_search(nums: List[int], target: int) -> int:
    """返回 target 的下标，找不到返回 -1。"""
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = left + (right - left) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def lower_bound(nums: List[int], target: int) -> int:
    """返回第一个 >= target 的下标；若不存在返回 len(nums)。"""
    left, right = 0, len(nums)
    while left < right:
        mid = left + (right - left) // 2
        if nums[mid] < target:
            left = mid + 1
        else:
            right = mid
    return left


def upper_bound(nums: List[int], target: int) -> int:
    """返回第一个 > target 的下标；若不存在返回 len(nums)。"""
    left, right = 0, len(nums)
    while left < right:
        mid = left + (right - left) // 2
        if nums[mid] <= target:
            left = mid + 1
        else:
            right = mid
    return left
