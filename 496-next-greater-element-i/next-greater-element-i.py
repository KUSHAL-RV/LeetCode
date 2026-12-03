class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        dict={}
        res=[]
        for i in range(len(nums2)):
            k=1
            while i+k<len(nums2):
                if nums2[i]<nums2[i+k]:
                    dict[nums2[i]]=nums2[i+k]
                    break
                else:
                    k+=1
            else:
                dict[nums2[i]]=-1
        for j in range(len(nums1)):
                res.append(dict[nums1[j]])
        
        return res

        