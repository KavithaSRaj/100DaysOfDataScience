"""Two Sum (Problem 1): Given an array of integers nums and an integer target, 
return indices of the two numbers such that they add up to target."""

def two_sum(nums, target):
    
    if not nums:
        return []
    
    num_idx = {}
       
    for i, num in enumerate(nums):
        complement = target - num
        if complement in num_idx:
            return [num_idx[complement], i]
        num_idx[num] = i
    return []

nums = [1,3,6,1,2,9]
target = 7

print(two_sum(nums, target))