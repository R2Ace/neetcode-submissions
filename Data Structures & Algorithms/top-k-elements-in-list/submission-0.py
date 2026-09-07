class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {} #keep track of most seen elements, key is freq and value is element
        
        for num in nums:
            if num in freq:
                freq[num] = freq[num] + 1
            else:
                freq[num] = 1

        buckets = [[] for i in range(len(nums) + 1)]

        for num, count in freq.items():
            buckets[count].append(num)
        
        res = []
        for i in range(len(buckets) -1, -1, -1):
            for num in buckets[i]:
                res.append(num)
                if len(res) == k:
                    return res

        return res




        
        