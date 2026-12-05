class Solution:
    def maximalRectangle(self, matrix: list[list[str]]) -> int:
        rows=len(matrix)
        cols=len(matrix[0])
        height=[0]*cols
        max_a=0

        for i in range(rows):
            for j in range(cols):
                if matrix[i][j]=="1":
                    height[j]+=1
                else:
                    height[j]=0
            st=[]
            for j in range(cols+1):
                curr=height[j]if j<cols else 0
                while st and height[st[-1]]>curr:
                    h=height[st.pop()]
                    width=j if not st else j-st[-1]-1
                    area=h*width
                    max_a=max(max_a,area)
                st.append(j)
        return max_a
