class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dic = {}
        dic1 = {}

        for i in s:
            dic[i] = dic.get(i, 0) + 1

        for i in t:
            dic1[i] = dic1.get(i, 0) + 1

        return dic == dic1



        