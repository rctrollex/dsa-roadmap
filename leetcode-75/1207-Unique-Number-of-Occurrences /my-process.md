# 1071. Greatest Common Divisor of Strings

**Difficulty:** Easy (with a classic math-trick twist)\
**Pattern:** Math / String Divisibility & Early-Return Imposter Guardrail\
**Date Solved:** January 1, 2027

---

## 1. Human Thinking (The Core Insight)

Imagine two ribbons built from repeating tiles:

* `str1 = "ABABAB"` (3 tiles of `"AB"`)
* `str2 = "ABAB"` (2 tiles of `"AB"`)

We want the **largest single tile** `x` that can perfectly build *both* ribbons with no leftovers.

### Why `set` / Dictionary Doesn't Work

A `set` destroys **order** and **duplicates**, which strings strictly depend on:

* `"ABAB"` and `"BABA"` share the same set `{'A', 'B'}`, yet `"AB"` cannot build `"BABA"`.
* `"AAB"` loses its duplicate `'A'` when converted to a set.

---

## 2. The Math Logic

### Truth #1: The Imposter Guardrail (`str1 + str2 != str2 + str1`)

If both strings are made from the exact same repeating tile `x`:

* `str1` is `x` repeated $m$ times.
* `str2` is `x` repeated $n$ times.

Because $m + n = n + m$, concatenating them in either order **must** produce the exact same string:

$$
\text{str1} + \text{str2} == \text{str2} + \text{str1}
$$

* **Valid:** `"ABABAB" + "ABAB"` = `"ABABABABAB"` == `"ABAB" + "ABABAB"`
* **Imposter:** `"AAAAAB" + "AAA"` = `"AAAAABAAA"` != `"AAAAAAAAAB"` $\rightarrow$ return `""` immediately.

### Truth #2: Length = Numeric GCD

Once the guardrail passes, a common repeating tile is guaranteed to exist. The length of the **largest** possible tile must be the **Greatest Common Divisor (GCD)** of the two string lengths:

$$
\text{gcd\_len} = \gcd(\text{len(str1)}, \text{len(str2)})
$$

* Example: $\gcd(6, 4) = 2 \rightarrow$ `str1[:2]` = `"AB"`.

---

## 3. Algorithm (5-Step Template)

1. **I/O & Goal:** Take two uppercase strings `str1`, `str2`; return the largest string `x` dividing both, or `""` if none exists.
2. **Guardrails (Imposter Check):** If `str1 + str2 != str2 + str1`, return `""`.
3. **State:** Compute `gcd_len` from `len(str1)` and `len(str2)`.
4. **Loop / Stop / Update Triggers:** None required when using `math.gcd` (or use the Euclidean loop `while b != 0: a, b = b, a % b`).
5. **Final Return:** Slice and return `str1[:gcd_len]`.

---

## 4. Python Implementation

### Approach A: Optimal (Using `math.gcd`)

```python
import math

class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        # Guardrail: catch imposters that don't share the same repeating base
        if str1 + str2 != str2 + str1:
            return ""
        
        gcd_len = math.gcd(len(str1), len(str2))
        return str1[:gcd_len]
```

### Approach B: Manual GCD (Euclidean Algorithm — No Import)

```python
class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        if str1 + str2 != str2 + str1:
            return ""
        
        a, b = len(str1), len(str2)
        while b != 0:
            a, b = b, a % b
            
        return str1[:a]
```

---

## 5. Complexity Analysis

* **Time Complexity:** $O(m + n)$, where $m = \text{len(str1)}$ and $n = \text{len(str2)}$. Comparing the concatenated strings takes linear time; computing GCD takes $O(\log(\min(m, n)))$.
* **Space Complexity:** $O(m + n)$ for storing the concatenated strings `str1 + str2` and `str2 + str1`.

---

## 6. Key Takeaway / Re-Solve Note

> **String Divisibility Pattern:** Don't loop character-by-character or use sets. Run the **imposter guardrail** (`str1 + str2 != str2 + str1`), then return `str1[:gcd(len(str1), len(str2))]`.

* **Next Re-solve Goal:** Try writing **Approach B** (the manual Euclidean loop) from scratch without looking at `math.gcd`.