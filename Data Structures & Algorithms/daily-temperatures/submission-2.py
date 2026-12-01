class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        heap_stack = []
        res = [0] * len(temperatures)

        for idx,temp in enumerate(temperatures):
            while heap_stack:
                temp2,idx2 = heap_stack[0]
                if temp2 < temp:
                    temp2, idx2 = heapq.heappop(heap_stack)
                    res[idx2] = idx-idx2
                else:
                    break
            heapq.heappush(heap_stack,(temp,idx))
        return res
                




        # for idx,temp in enumerate(temperatures):
        #     if heap_stack:
        #         while heap_stack:
        #             temp2,idx2 = heap_stack[0]
        #             if temp2 < temp:
        #                 temp2, idx2 = heapq.heappop(heap_stack)
        #                 res_dict[temp2] = idx-idx2
        #             else:
        #                 break
        #     heapq.heappush(heap_stack,(temp,idx))

        # if heap_stack:
        #     for i in range(len(heap_stack)):
        #         res_dict[heap_stack[i][0]] = 0

        # res = []
        # for temp in temperatures:
        #     res.append(res_dict[temp])
        
        # return res

