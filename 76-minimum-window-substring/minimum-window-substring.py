class Solution:
    from collections import Counter
    def minWindow(self, s: str, t: str) -> str:
        need=Counter(t)
        have=0
        min_l=float('inf')
        left=start=0
        for right, char in enumerate(s):
            if need[char]>0:
                have+=1
            need[char]-=1

            while have==len(t):
                if right-left+1<min_l:
                    min_l=right-left+1
                    start=left

                need[s[left]]+=1
                if need[s[left]]>0:
                    have-=1
                left+=1
        return "" if min_l==float('inf') else s[start:start+min_l]
            


        

        