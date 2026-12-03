class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        st=[]
        max_a=0
        heights.append(0)
        for i,h in enumerate(heights):
            while st and heights[st[-1]]>h:
                height=heights[st.pop()]
                width = i if not st else i-st[-1]-1
                max_a=max(max_a,height*width)
            st.append(i)
        return max_a