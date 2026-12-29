class Solution(object):
    def findDifference(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[List[int]]
        """
        answer1 = []
        answer2 = []

        # for num in nums1:
        #     for number in nums2:
        #         if num  != number:
        #             answer1.append(num)
        #             answer2.append(number)

        # return [answer1, answer2]

        seen1 = {}
        for i, num in enumerate(nums1):
            seen1[num] = i

        seen2 = {}
        for i, num in enumerate(nums2):
            seen2[num] = i

        for seen in seen1:
            if seen not in seen2:
                answer1.append(seen)

        for seen in seen2:
            if seen not in seen1:
                answer2.append(seen)

        return [answer1, answer2]
