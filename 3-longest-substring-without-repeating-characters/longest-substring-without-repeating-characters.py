class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        sett=set()
        l=0
        r=0
        n=len(s)
        max_l=0
        while r<n:
            if s[r] not in sett:
                sett.add(s[r])
                max_l=max(max_l,r-l+1)
                r+=1
            else:
                sett.remove(s[l])
                l+=1
        return max_l

                

        