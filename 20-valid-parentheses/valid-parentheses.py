class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {
        ')': '(',
        '}': '{',
        ']': '['
        }
        st=[]
        for char in s:
            if char in pairs:
                if not st or st.pop()!= pairs[char]:
                    return False
            else:
                st.append(char)
        return len(st)==0