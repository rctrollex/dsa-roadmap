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
```

### What Went Wrong Here?

1. **Comparing One Pair at a Time:** Checking `if num != number` inside a nested loop appends `num` every time it mismatches *any* single element in `nums2`, rather than checking if it is absent from the *entire* list.
2. **Duplicates:** Nothing prevented the same number from being appended to `answer1` or `answer2` multiple times.

---

## Attempt 2: Accepted Solution (Hash Maps)

Solved in **17 minutes**, zero AI, pure problem-solving. Pivoted from nested loops to dictionaries (`seen1` and `seen2`) to automatically deduplicate both arrays before checking membership.

```python
class Solution(object):
    def findDifference(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[List[int]]
        """
        answer1 = []
        answer2 = []

        seen1 = {}
        for i, num in enumerate(nums1):
            seen1[num] = i

        seen2 = {}
        for i, num in enumerate(nums2):
            seen2[num] = i
        
        for seen in seen1:
            if seen not in nums2:
                answer1.append(seen)

        for seen in seen2:
            if seen not in nums1:
                answer2.append(seen)

        return [answer1, answer2]
```

### Current Status

**Result:** Accepted (in 17 minutes!) **Time Complexity:** $O(n \times m)$ — Because `if seen not in nums2:` checks against a **list**, Python scans through the entire list on each lookup. **Space Complexity:** $O(n + m)$ — For storing `seen1` and `seen2`.

---

### 1. One-Word Fix (Using the Dictionaries Already Built)

Swap `nums2` $\rightarrow$ `seen2` and `nums1` $\rightarrow$ `seen1`. Checking membership in a dictionary (hash map) is instant $O(1)$ instead of $O(n)$.

```python
for seen in seen1:
    if seen not in seen2:
        answer1.append(seen)

for seen in seen2:
    if seen not in seen1:
        answer2.append(seen)
```

### 2. The Set Theory Shortcut (Set Difference)

Think of two overlapping Venn diagram circles: **Circle A** (`set1`) and **Circle B** (`set2`). Set difference ($A \setminus B$) keeps everything in Circle A that isn't in Circle B.

```python
class Solution(object):
    def findDifference(self, nums1, nums2):
        set1, set2 = set(nums1), set(nums2)
        return [list(set1 - set2), list(set2 - set1)]
```

### Final Status

**Result:** Accepted **Time Complexity:** $O(n + m)$ **Space Complexity:** $O(n + m)$

### Key Takeaway

* A `set` is essentially a dictionary with only keys—great whenever you need to deduplicate and do fast $O(1)$ lookups.
* The one-liner `list(set1 - set2)` isn't magic; it's just Python's built-in shortcut for the exact same deduplicate-and-check pattern I built from scratch with `seen1` and `seen2`.