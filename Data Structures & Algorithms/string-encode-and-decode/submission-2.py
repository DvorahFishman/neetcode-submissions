class Solution:

    def encode(self, strs: List[str]) -> str:
        return "".join(f"{len(s)}#{s}" for s in strs)


    def decode(self, s: str) -> List[str]:
        i = 0
        decode_list = []
        while i < len(s):
            idx = s.find("#", i, len(s))
            curr_len = int(s[i: idx])
            decode_list.append(s[idx + 1: idx + 1 + curr_len])
            i = idx + 1 + curr_len
        return decode_list