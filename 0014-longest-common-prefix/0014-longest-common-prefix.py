
class Solution(object):
    def longestCommonPrefix(self, strs):

        if not strs:
            return ''

        prefix = ''

        for i in strs:
            if len(i) < len(prefix) or prefix == '':
                prefix = i

        need = len(strs)
        count = 0
        result = ''

        while prefix:
            count = 0

            for i in strs:
                if prefix == i[0:len(prefix)]:
                    count += 1

            if need == count:
                return prefix

            prefix = prefix[:-1]

        return ''
