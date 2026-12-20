class Solution:
    def appendCharacters(self, s: str, t: str) -> int:
        curr_s = 0
        curr_t = 0
        while curr_s < len(s) and curr_t < len(t):
            if s[curr_s] == t[curr_t]:
                curr_s += 1
                curr_t += 1
            else:
                curr_s += 1
        return len(t) - curr_t



        
        