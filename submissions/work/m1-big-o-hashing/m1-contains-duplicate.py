def contains_duplicate(nums):
    # Brute force: compare every pair of items          -> O(n²)
    # Better: remember the numbers you have seen in a set -> O(n)
  l = list(set(nums.copy()))
  if l == nums:
    return False
  else:
    return True

  # return False if list(set(nums.copy())) == nums else True 

print(contains_duplicate([1, 2, 3, 1]))
print(contains_duplicate([1, 2, 3, 4]))
