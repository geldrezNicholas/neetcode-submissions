class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:

        combArray = [(pos, spd) for pos, spd  in zip(position, speed)]
        
        combArray = sorted(combArray)
        stack = []
        
        for i in range(len(combArray) - 1, -1, -1):
            time = (target - combArray[i][0])/combArray[i][1]
            stack.append(time)

            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()

        return len(stack)
       

