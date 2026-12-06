# Contains Duplicate
# https://neetcode.io/problems/duplicate-integer/question

nums = [1, 2, 3, 3]


def duplicate(nums):
    seen = set()
    for n in nums:
        if n in seen:
            return True
        else:
            seen.add(n)
    return False
print(duplicate(nums))