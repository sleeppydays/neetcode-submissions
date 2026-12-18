class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anaMap = defaultdict(list)
        out_arr = []
        for word in strs:
            count = [0] * 26
            for letter in word:
                idx = ord(letter) - 97
                count[idx] += 1
            
            anaMap[tuple(count)].append(word)

        return list(anaMap.values())