class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dictt = {}
        max = 0
        for num in nums:
            dictt[num] = dictt.get(num,0) + 1
        sorted_list = sorted(dictt.items(),key = lambda ele:ele[1])
        soln = []
        l = len(sorted_list)
        for i in range(l-k,l):
            soln.append(sorted_list[i][0])
        return soln

        
        
        