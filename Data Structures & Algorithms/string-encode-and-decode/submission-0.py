class Solution:

    def encode(self, strs: List[str]) -> str:
        bigs = []
        for string in strs:
            number_count = 0
            for char in string:
                number_count += 1
            bigs.append(str(number_count) + "#" + string)
        
        return "".join(bigs)

    def decode(self, s: str) -> List[str]:
        bigs = []
        i = 0
        #.  5#Hello5#World

        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            length = int(s[i:j])
            word_start = j + 1
            word_end = j + length + 1
            bigs.append(s[word_start : word_end])
            i = word_end
        
        return bigs


