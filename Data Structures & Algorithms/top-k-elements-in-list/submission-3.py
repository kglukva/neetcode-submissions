class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
       
        d = dict()
        for x in nums:
            if x in d:
                d[x] += 1
            else:
                d[x] = 1
        a = []
        for key in d:
            a.append([d[key], key])
        a.sort(reverse = True)
        res = []
        for i in range(k):
            if len(a) <= i:
                res.append(a[len(a)-1][1])
            else:
                res.append(a[i][1])
        return res