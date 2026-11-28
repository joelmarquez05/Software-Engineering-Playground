class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        max_length = 0
        prefix_sum_index = {0: -1}
        prefix_nums = []
        total = 0
        for number in nums:
            if number == 0:
                total -= 1
            else:
                total += number
            prefix_nums.append(total)

        for i, number in enumerate(prefix_nums):
            if number in prefix_sum_index:
                max_length = max(max_length, i - prefix_sum_index[number])
            else:
                prefix_sum_index[number] = i
        
        return max_length

        # [0,1,1,0,1,0]
        # [-1,1,1,-1,1,-1]
        # [-1,0,1,-1,0,-1]

        # time complexity: O(n)
        # space complexity: O(n)