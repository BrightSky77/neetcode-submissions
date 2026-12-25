class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = sorted(zip(position,speed),reverse=True)
        stack = []
        for p,s in cars:
            curr_time = (target-p)/s
            if not stack or curr_time > stack[-1]:
                stack.append(curr_time)
        return len(stack)



        # for p,s in zip(position,speed):
        #     sorted_pos.append((p,s))
        
        # sorted_pos.sort(reverse=True)
        # stack = [sorted_pos[0]]
        # p,s = stack[0]
        # prev_time = (target-p)/s

        # for i in range(1,len(sorted_pos)):
        #     p,s = sorted_pos[i]
        #     curr_time = (target-p)/s
        #     if curr_time <= prev_time:
        #         stack.pop()
        #         stack.append(sorted_pos[i])
        #         continue
        #     stack.append(sorted_pos[i])
        #     prev_time = curr_time
        # return len(stack)
