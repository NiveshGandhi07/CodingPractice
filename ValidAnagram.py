#Valid anagram
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
    #     #time complexity = O(s+t), space complexity = O(s+t) need some extra memory
    #     if len(s) != len(t): 
    #         return False

    #     countS, countT = {}, {}
    #     for i in range(len(s)):
    #         countS[s[i]]= 1+ countS.get(s[i],0)
    #         countT[t[i]]= 1+ countT.get(t[i],0)
    #     for c in countS:
    #         if countS[c] != countT.get(c,0):
    #             return False
    #     return True

    # #other way
        return Counter(s)==Counter(t) #almost same time and space complexity


    #sort botha arrays and compare if strings are same 
        #return sorted(s) == sorted(t) #no extra space O(1), time complexity same? 
        