# 2215. Find the Difference of Two Arrays

**Goal:** Given two 0-indexed integer arrays `nums1` and `nums2`, return a list `answer` of size 2 where:
* `answer[0]` is a list of all distinct integers in `nums1` which are not present in `nums2`.
* `answer[1]` is a list of all distinct integers in `nums2` which are not present in `nums1`.

*(Note: Integers in the lists may be returned in any order.)*

## The Thought Process

### Human Intuition
1. Look at the numbers in `nums1` and keep them in mind.
2. Search in `nums2` to see if each number is in there.
   * If the number is not in `nums2` $\rightarrow$ put it in the first answer list (`answer1`).
3. Repeat the exact same process in reverse for `nums2` vs. `nums1` and put missing numbers in `answer2`.

### Algorithm Draft
**I/O:**
1. Initialize `answer1 = []`
2. Initialize `answer2 = []`

**Loops and Conditions:**
1. Loop through the first list (`nums1`).
2. Loop through the second list (`nums2`).
3. Compare if the number in the first list is the same as the one in the second one; if not, add it to the answer list at the outer loop.

---

## Attempt 1: The Nested Loop Draft

```python
class Solution(object):
    def findDifference(self, nums1, nums2):
        answer1 = []
        answer2 = []

        # for num in nums1:
        #     for number in nums2:
        #         if num != number:
        #             answer1.append(num)
        #             answer2.append(number)
        
        # return [answer1, answer2]
