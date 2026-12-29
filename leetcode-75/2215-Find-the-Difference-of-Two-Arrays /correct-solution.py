# This is just simple basic Implementation using pythons sets, and Set difference Math

def findDifference(self, nums1, nums2):
    set1, set2 = set(nums1), set(nums2)
    return [list(set1 - set2), list(set2 - set1)]
