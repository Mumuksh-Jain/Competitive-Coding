class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        nums1=list(nums)
        count={}
        for i in nums1:
            count[i]=count.get(i,0)+1
        for i in nums1:
            if count[i]>1:
                return True
        return False
        