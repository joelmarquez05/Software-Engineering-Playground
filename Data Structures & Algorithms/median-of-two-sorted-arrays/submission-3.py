class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:

        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        m, n = len(nums1), len(nums2)

        left = 0
        right = m

        while left <= right:

            p1 = (left + right) // 2

            p2 = (m + n + 1) // 2 - p1

            L1 = nums1[p1 - 1] if p1 > 0 else float("-inf")
            R1 = nums1[p1] if p1 < m else float("inf")

            L2 = nums2[p2 - 1] if p2 > 0 else float("-inf")
            R2 = nums2[p2] if p2 < n else float("inf")

            if L1 <= R2 and L2 <= R1:

                if (m + n) % 2 == 1:
                    return max(L1, L2)

                return (max(L1, L2) + min(R1, R2)) / 2

            elif L1 > R2:
                right = p1 - 1

            else:
                left = p1 + 1

    # Time complexity: O(log(min(m, n))
    # Space complexity: O(1)