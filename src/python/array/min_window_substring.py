"""LeetCode 76. Minimum Window Substring"""

from collections import Counter


def min_window(s: str, t: str) -> str:
    """滑动窗口 + 计数。

    时间复杂度: O(|s| + |t|)
    空间复杂度: O(|字符集|)
    """
    if not s or not t:
        return ""

    need = Counter(t)
    missing = len(t)
    left = 0
    best_len = float("inf")
    best_l = 0

    for right, ch in enumerate(s):
        if need[ch] > 0:
            missing -= 1
        need[ch] -= 1

        while missing == 0:
            window_len = right - left + 1
            if window_len < best_len:
                best_len = window_len
                best_l = left

            left_ch = s[left]
            need[left_ch] += 1
            if need[left_ch] > 0:
                missing += 1
            left += 1

    if best_len == float("inf"):
        return ""
    return s[best_l : best_l + best_len]


if __name__ == "__main__":
    assert min_window("ADOBECODEBANC", "ABC") == "BANC"
    print("min_window passed")
