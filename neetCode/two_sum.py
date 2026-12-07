nums = [3,4,5,6]
target = 7

def twoSum(nums, target):
    valIndex = {}
    for i in range(len(nums)):
        print(i, valIndex)
        d = target - nums[i]
        print(d)
        if d in valIndex:
            print(nums[i], "=", d)
            return [valIndex[d], i]
        valIndex[nums[i]] = i
    return




print(twoSum(nums, target))