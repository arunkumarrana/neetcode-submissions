class Solution:
    def validWordAbbreviation(self, word: str, abbr: str) -> bool:
        i=0
        j=0
        while i<len(word) and j<len(abbr):
            if word[i]==abbr[j]:
                i+=1
                j+=1
            elif abbr[j] == '0' or not abbr[j].isdigit():
                return False
            else:
                ch = 0
                while j<len(abbr) and abbr[j].isdigit():
                    ch = ch*10 + int(abbr[j])
                    j+=1
                i += ch
        return i == len(word) and j==len(abbr)
