"""
Group Anagrams (Medium)
https://leetcode.com/problems/group-anagrams/

Approach: anagrams share the same 26-letter frequency signature. Build a
tuple of counts per word and use it as a dict key to bucket the words.
Time: O(n * k) where k = max word length, Space: O(n * k).
"""

from collections import defaultdict


def group_anagrams(strs: list[str]) -> list[list[str]]:
    groups: dict[tuple[int, ...], list[str]] = defaultdict(list)
    for word in strs:
        counts = [0] * 26
        for ch in word:
            counts[ord(ch) - ord("a")] += 1
        groups[tuple(counts)].append(word)
    return list(groups.values())


def _normalize(groups: list[list[str]]) -> list[list[str]]:
    """Order-insensitive form for comparison (LeetCode accepts any order)."""
    return sorted(sorted(g) for g in groups)


def _test():
    assert _normalize(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])) == _normalize(
        [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]
    )
    assert _normalize(group_anagrams([""])) == [[""]]
    assert _normalize(group_anagrams(["a"])) == [["a"]]
    print("group_anagrams: all tests passed")


if __name__ == "__main__":
    _test()
