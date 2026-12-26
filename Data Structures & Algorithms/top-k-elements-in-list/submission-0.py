class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        result = {}
        array = []

        for num in nums:
            if num not in result:
                result[num] = 0
            if num in result:
                result[num] += 1
        
        while k > 0:
            maximum = max(result, key=result.get)
            array.append(maximum)
            del result[maximum]
            k -= 1
        
        return array

        
            
