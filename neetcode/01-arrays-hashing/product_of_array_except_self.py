"""
Product of Array Except Self (Medium)
https://leetcode.com/problems/product-of-array-except-self/

Approach: prefix/suffix products without division. First pass fills
answer[i] with the product of everything left of i; second pass (right to
left) multiplies in a running product of everything right of i.
Time: O(n), Space: O(1) extra (output array excluded).
"""


def product_except_self(nums: list[int]) -> list[int]:
    n = len(nums)
    answer = [1] * n

    prefix = 1
    for i in range(n):
        answer[i] = prefix
        prefix *= nums[i]

    suffix = 1
    for i in range(n - 1, -1, -1):
        answer[i] *= suffix
        suffix *= nums[i]

    return answer


def _test():
    assert product_except_self([1, 2, 3, 4]) == [24, 12, 8, 6]
    assert product_except_self([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]
    print("product_except_self: all tests passed")


if __name__ == "__main__":
    _test()
