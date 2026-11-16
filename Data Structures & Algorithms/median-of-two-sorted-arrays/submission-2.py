class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        iterator_first = 0
        iterator_second = 0
        sorted_list = []

        while iterator_first < len(nums1) and iterator_second < len(nums2):
            if nums1[iterator_first] < nums2[iterator_second]:
                sorted_list.append(nums1[iterator_first])
                iterator_first += 1
            elif nums1[iterator_first] > nums2[iterator_second]:
                sorted_list.append(nums2[iterator_second])
                iterator_second += 1
            else:
                sorted_list.append(nums1[iterator_first])
                sorted_list.append(nums2[iterator_second])
                iterator_first += 1
                iterator_second += 1
        
        if iterator_first == len(nums1):
            for i in range(iterator_second, len(nums2)):
                sorted_list.append(nums2[i])
        if iterator_second == len(nums2):
            for i in range(iterator_first, len(nums1)):
                sorted_list.append(nums1[i])

        if (len(nums1) + len(nums2)) % 2 != 0:
            return sorted_list[(len(sorted_list)-1)//2]
        else:
            middle_left = sorted_list[(len(sorted_list)-1)//2]
            middle_right = sorted_list[(len(sorted_list))//2]
            return (middle_left + middle_right) / 2
    
    #  time complexity: O(m+n)
    # space complexity: O(n+m)

    # [1, 2], [3]