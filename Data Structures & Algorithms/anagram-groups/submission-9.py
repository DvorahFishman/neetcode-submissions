class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)
        for word in strs:
            curr_word = "".join(sorted(word))
            groups[curr_word].append(word)
        return list(groups.values())