class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        i = 0
        j = 1
        seen = {}
        for num in nums:
            component = target - num
            if component in seen:
                j = seen[component]
                
                return [j,i]
            seen[num] = i
            i+=1
        return[-1,-1]
        