class Solution(object):
    def relativeSortArray(self, arr1, arr2):
        freq = {}

        for num in arr1:
            freq[num] = freq.get(num, 0) + 1

        result = []

        for num in arr2:
            result.extend([num] * freq[num])
            freq[num] = 0

        remaining = []

        for num in freq:
            if freq[num] > 0:
                remaining.extend([num] * freq[num])

        remaining.sort()
        result.extend(remaining)

        return result