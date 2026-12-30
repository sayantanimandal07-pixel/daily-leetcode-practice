class Solution(object):
    def kthDistinct(self, arr, k):
        s = set()
        same = set()

        for word in arr:
            if word in s:
                same.add(word)
            else:
                s.add(word)

        for word in arr:
            if word not in same:
                k -= 1

                if k == 0:
                    return word

        return ""