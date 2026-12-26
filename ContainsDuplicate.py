#Contains Duplicate
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        #we can compare everythig but that would : time = o(n^2) space =no extra space o(1)
        # we can sort and check neighbours : time= 0(nlogn)  space = o(1)
        #we can use a hashset in O(1) time, and directly check if 1 exits in hash map and insert, and then when it checks for a number that alr exists, duplicate
        hashset = set()

        for n in nums:
            if n in hashset:
                return True
            hashset.add(n)
        return False
