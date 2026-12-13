from typing import List

def containsDuplicate(nums: List[int]) -> bool:
     '''Return True if any value appears at least twice in nums.'''
     seen = set()
     for num in nums:
         if num in seen:
             return True
         seen.add(num)
     return False