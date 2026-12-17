class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        dict_counter = {}
     
        for char_s, char_t in zip(s,t):
            dict_counter[char_s] = dict_counter.get(char_s, 0) + 1
            dict_counter[char_t] = dict_counter.get(char_t, 0) - 1

        return all(value == 0 for value in dict_counter.values())