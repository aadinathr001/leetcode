# s = "luffy is still joyboy"

class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        text = ""
        text = text + s.strip()
        temp1 = ""
        templist=[]
        for x in text:
            if x != " ":
                temp1 = temp1 + x
            elif x == " ":
                templist.append(temp1)
                temp1 = ""
            
        if temp1:
            templist.append(temp1)

        max=0
        for x in templist:
            if len(x) > 0:
                max = len(x)
        return max

# sol = Solution()
# print(sol.lengthOfLastWord(s))