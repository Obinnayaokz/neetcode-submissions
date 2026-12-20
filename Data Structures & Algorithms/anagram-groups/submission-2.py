class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        matches = defaultdict(list)
        for i in strs:
            sorted_i = "".join(sorted(i))
            matches[sorted_i].append(i)

        return list(matches.values())
        