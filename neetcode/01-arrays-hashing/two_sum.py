"""
Two Sum (Easy)
https://leetcode.com/problems/two-sum/

Approach: one pass with a hash map from value -> index. For each num, check
whether its complement (target - num) was already seen; if so, return both
indices. Otherwise record num's index.
Time: O(n), Space: O(n).
"""


def two_sum(nums: list[int], target: int) -> list[int]:
    seen: dict[int, int] = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []


def _test():
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([3, 3], 6) == [0, 1]
    print("two_sum: all tests passed")


if __name__ == "__main__":
    _test()
