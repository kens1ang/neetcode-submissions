class Solution:

    def encode(self, strs: List[str]) -> str:
        #4,4,#aaaabbbb
        res = []
        if not strs:
            return ""
        for s in strs:
            res.append(str(len(s)))
            res.append(',')
        res.append('#')
        res.append(''.join(strs))
        return ''.join(res)

    def decode(self, s: str) -> List[str]:
        #4,4,#aaaabbbb
        if not s:
            return []
        res, sizes, i = [], [], 0
        while s[i] != '#':
            j = i
            while s[j] != ',':
                j += 1
            sizes.append(int(s[i:j]))
            i = j + 1
        i += 1
        for sz in sizes:
            res.append(s[i:i + sz])
            i += sz
        return res
        
        
        
        



        


        

        
