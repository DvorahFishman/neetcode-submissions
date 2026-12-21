class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sorted_words = {}
        group_anagrams = []
        for word in strs:
            curr_word = "".join(sorted(word))
            sorted_words[curr_word] = sorted_words.get(curr_word, []) + [word]
        return list(sorted_words.values())


        