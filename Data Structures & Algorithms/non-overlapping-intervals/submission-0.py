class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        #intervals = [[1,2],[1,4],[2,4]]
        cnt = 0
        cur_end = intervals[0][1]
        for interval in intervals[1:]:
            s,e = interval
            if s >= cur_end: #다음 interval과 겹치지 않을때
                cur_end = e
            elif s < cur_end: #겹칠때
                cur_end = min(cur_end,e)
                cnt += 1
        return cnt



