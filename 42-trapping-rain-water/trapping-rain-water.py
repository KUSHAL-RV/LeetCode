class Solution:
    def trap(self, height: list[int]) -> int:
        n=len(height)
        maxl=0
        maxr=0
        l=0
        r=n-1
        water=0
        while r>l:
            if height[l]<height[r]:
                maxl=max(maxl,height[l])
                water+=maxl-height[l]
                l+=1
            else:
                maxr=max(maxr,height[r])
                water+=maxr-height[r]
                r-=1
        return water
        