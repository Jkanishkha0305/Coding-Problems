"""
Top K Frequent Elements (Medium)
https://leetcode.com/problems/top-k-frequent-elements/

Approach: bucket sort by frequency. Count each number, then place it in
bucket[count] (counts range 1..n). Walk buckets from highest count down,
collecting numbers until we have k of them.
Time: O(n), Space: O(n).
"""

from collections import Counter


def top_k_frequent(nums: list[int], k: int) -> list[int]:
    counts = Counter(nums)
    buckets: list[list[int]] = [[] for _ in range(len(nums) + 1)]
    for num, freq in counts.items():
        buckets[freq].append(num)

    result: list[int] = []
    for freq in range(len(buckets) - 1, 0, -1):
        for num in buckets[freq]:
            result.append(num)
            if len(result) == k:
                return result
    return result


def _test():
    assert sorted(top_k_frequent([1, 1, 1, 2, 2, 3], 2)) == [1, 2]
    assert top_k_frequent([1], 1) == [1]
    assert sorted(top_k_frequent([1, 2, 1, 2, 1, 2, 3, 1, 3, 2], 2)) == [1, 2]
    print("top_k_frequent: all tests passed")


if __name__ == "__main__":
    _test()
