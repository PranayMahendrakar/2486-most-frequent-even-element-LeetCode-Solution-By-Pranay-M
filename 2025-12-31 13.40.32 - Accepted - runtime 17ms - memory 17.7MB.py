class Solution:
    def mostFrequentEven(self, nums: List[int]) -> int:
        from collections import Counter
        
        even_nums = [n for n in nums if n % 2 == 0]
        
        if not even_nums:
            return -1
        
        count = Counter(even_nums)
        max_freq = max(count.values())
        
        # Find smallest with max frequency
        result = min(n for n, freq in count.items() if freq == max_freq)
        
        return result