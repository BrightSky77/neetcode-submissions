from collections import Counter
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count_task = Counter(tasks)
        task_heap = []
        for _,value in count_task.items():
            task_heap.append(-value)
        
        heapq.heapify(task_heap)

        q = deque()
        time = 0
        while q or task_heap:
            time += 1
            if task_heap:
                p = heapq.heappop(task_heap)
                p += 1
                if p:
                    q.append((p,time+n))
            else:
                time = q[0][1]
            
            if q and q[0][1] == time:
                sl_q = q.popleft()[0]
                heapq.heappush(task_heap,sl_q)

            

        return time
            



