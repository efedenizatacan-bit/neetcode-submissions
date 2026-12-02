class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        lister = []
        for number in nums:
            if number not in count:
                count[number] = 1
            else:
                count[number] += 1
        
        for j in range(k):
            highest_key = max(count, key=count.get)
            lister.append(highest_key)
            count.pop(highest_key)

        return lister
        