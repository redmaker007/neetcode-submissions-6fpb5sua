class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        t_dict ={}
        ans = []
        for _str in strs:
            key = tuple(sorted(_str))
            if key in t_dict:
                t_dict[key].append(_str)
            else:
                t_dict[key] = [_str]
        for k in t_dict:
            ans.append(t_dict[k])
        return ans

            



        