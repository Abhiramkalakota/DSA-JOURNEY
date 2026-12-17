class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        stack = []
        maxarea = 0
        heights.append(0)

        for i in range(len(heights)):
            while stack and heights[i] < heights[stack[-1]]:
                h = heights[stack.pop()]

                if stack:
                    w = i - stack[-1] - 1
                else:
                    w = i
                area=h*w
                maxarea=max(area,maxarea)
            stack.append(i)
        return maxarea
            