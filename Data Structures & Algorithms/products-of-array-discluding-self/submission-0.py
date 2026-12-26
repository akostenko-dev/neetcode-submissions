class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        result = [1] * n

        # туда: записываем произведение всего, что слева
        left = 1
        for i in range(n):
            result[i] = left
            left *= nums[i]

        # обратно: умножаем на произведение всего, что справа
        right = 1
        for i in range(n - 1, -1, -1):
            result[i] *= right
            right *= nums[i]

        return result