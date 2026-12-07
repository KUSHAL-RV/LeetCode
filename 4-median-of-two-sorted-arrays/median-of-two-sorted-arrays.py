class Solution:
    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:
        if len(nums1)>len(nums2):
            nums1,nums2=nums2,nums1
        m=len(nums1)
        n=len(nums2)
        l=0
        r=m

        while l<=r:
            i=(l+r)//2
            j=(m+n+1)//2-i

            a=nums1[i-1]if i>0 else float('-inf')
            b=nums1[i] if i<m else float('inf')
            c=nums2[j-1]if j>0 else float('-inf')
            d=nums2[j]if j<n else float('inf')

            if a<=d and c<=b:
                if (m+n)%2:
                    return max(a,c)
                return (max(a, c) + min(b, d)) / 2

            if a>d:
                r=i-1
            else:
                l=i+1



        
        