class Solution:
    def mostCommonWord(self, paragraph: str, banned: list[str]) -> str:
        x = paragraph.strip()
        x1 = x.lower()
        for punc in ",.!?;:'" :
            x1 = x1.replace(punc," ")
        dict1 = {}
        for x in x1.split():
            if x not in dict1:
                dict1[x] = 1
            else:
                dict1[x] = dict1[x] + 1
        max = 0
        for x in dict1:
            if x in banned:
                dict1[x] = 0
            if dict1[x] > max:
                max = dict1[x]
                index = x
        # print(x1.split())
        # print(dict1)
        return index

sol = Solution()
print(sol.mostCommonWord("Bob hit a ball, the hit BALL flew far after it was hit.", ["hit"]))
