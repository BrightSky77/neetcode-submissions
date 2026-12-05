class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        def euclidean(x,y):
            return x**2 + y**2
        
        max_heap = []
        for x,y in points:
            length = euclidean(x,y)
            heapq.heappush(max_heap,(-length,x,y))
            if len(max_heap) > k:
                heapq.heappop(max_heap)
        
        res = []
        for _,x,y in max_heap:
            res.append([x,y])
        return res


        