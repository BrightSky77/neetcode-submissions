class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # heap_stack = []
        # res = [0] * len(temperatures)

        stack = []
        res = [0] * len(temperatures)

        for i,t in enumerate(temperatures):
            while stack and stack[-1][0] < t:
                t2, idx2 = stack.pop()
                res[idx2] = i - idx2
            stack.append((t,i))
        return res


        # for idx,temp in enumerate(temperatures):
        #     while heap_stack and heap_stack[0][0] < temp:
        #         temp2, idx2 = heapq.heappop(heap_stack)
        #         res[idx2] = idx-idx2
        #     heapq.heappush(heap_stack,(temp,idx))
        # return res

