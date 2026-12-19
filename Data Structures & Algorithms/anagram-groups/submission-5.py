class Solution:
    
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = dict()
        final = []
        for x in strs:
            sort_x = "".join(sorted(x))
            if sort_x not in d:
                d[sort_x] = [x]
            else:
                d[sort_x].append(x)
        for key in d:
            final.append(d[key])
        return final
