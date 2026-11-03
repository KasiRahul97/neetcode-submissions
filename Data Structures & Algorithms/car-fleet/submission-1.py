class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        car=sorted(zip(position,speed),reverse=True)
        stack=[]
        n=len(position)
        for pos,spd in car:
            time=(target-pos)/spd
            if not stack or stack[-1]<time:
                stack.append(time)
        return len(stack)