class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        count_dict = {}
        for char in s:
            if char in count_dict:
                count_dict[char]+=1
            else:
                count_dict[char] = 1
        for char in t:
            if char in count_dict:
                count_dict[char] -=1
            else:
                count_dict[char] = -1
        for key in count_dict:
            if count_dict[key] != 0:
                return False
        return True
            