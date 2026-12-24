def prosek(nums):
    if len(nums) == 0: return None
    return sum(nums)/(len(nums)+1)

print(prosek([3,5,4]))
print(prosek([1]))