class Solution:

    def encode(self, strs: List[str]) -> str:
        #4,4,#aaaabbbb
        # if not strs:
        #     return ""
        # res = []
        # for s in strs:
        #     res.append(str(len(s)))
        #     res.append(',')
        # res.append('#')
        # res.append(''.join(strs))
        # return ''.join(res)

        # 4#aaaa4#bbbb
        res = []
        for s in strs:
            res.append(str(len(s)))
            res.append('#')
            res.append(s)
        return ''.join(res)

    def decode(self, s: str) -> List[str]:
        #4,4,#aaaabbbb
        # sizes, i, res = [], 0, []
        # while s[i] != '#':
        #     j = i
        #     while s[j] != ',':
        #         j += 1
        #     sizes.append(int(s[i:j]))
        #     i = j + 1
        # i += 1

        # for size in sizes:
        #     res.append(s[i:i + size])
        #     i += size
        # return res

        # 4#aaaa4#bbbb
        i, res = 0, []
        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1
            length = int(s[i:j])
            i = j + 1
            j = i + length
            res.append(s[i:j])
            i = j
        return res

        
