class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        final = []
        index= 1
        for num in nums:
            count[num] = count.get(num, 0) + 1
        sortedCount = dict(sorted(count.items(), key=lambda x: x[1], reverse= True))
        for each in sortedCount:
            if index <= k:
                final.append(each)
                index +=1
        return final

       