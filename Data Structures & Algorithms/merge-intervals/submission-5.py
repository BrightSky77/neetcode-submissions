class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        new_interval = [intervals[0]]

        for s,e in intervals[1:]:
            if new_interval[-1][1] < s:
                new_interval.append([s,e])
            else:
                new_interval[-1][1] = max(e,new_interval[-1][1])
        
        return new_interval
        


        #Time complexity : O(nlogn + n) = O(nlogn)
        #Space complexity :  O(n) => new_interval 
            