class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        new_list = defaultdict(list)
        for x in strs:
            y = "".join(sorted(x))
            new_list[y].append(x)

        return list(new_list.values())