class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        soln = []
        word_map = {}
        for word in strs:
            dicti = {}
            for char in word:
                dicti[char] = dicti.get(char,0) + 1
            key = tuple(sorted(dicti.items()))
            if key in word_map:
                word_map[key].append(word)
            else:
                word_map[key]=[word]
        soln = [] 
        for key in word_map:
            soln.append(word_map[key])
        return soln     


            



        