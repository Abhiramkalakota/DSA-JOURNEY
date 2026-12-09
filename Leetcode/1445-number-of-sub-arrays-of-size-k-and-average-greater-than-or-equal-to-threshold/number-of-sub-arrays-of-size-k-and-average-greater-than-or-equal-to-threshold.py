class Solution(object):
    def numOfSubarrays(self, arr, k, threshold):
        """
        :type arr: List[int]
        :type k: int
        :type threshold: int
        :rtype: int
        """
        i = 0
        j = k
        count = 0
        s = sum(arr[:k])

        while j <= len(arr):
            if (s/k)>=threshold:
                count += 1
            s -= arr[i]
            if j < len(arr):
                s += arr[j]
            i += 1
            j += 1

        return count
