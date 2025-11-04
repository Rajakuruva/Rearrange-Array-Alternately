#  Rearrange Array Alternately

##  Problem Statement
Given a sorted array, rearrange it alternately so that the first element is the maximum value, the second is the minimum value, the third is the second maximum, and so on.

You need to rearrange the array **alternately** without necessarily maintaining sorting order.

### Example
---

Input: [1, 2, 3, 4, 5, 6, 7]
Output: [7, 1, 6, 2, 5, 3, 4]

---


---

##  Approach 1: In-Place Rearrangement (Using Insert)
This approach modifies the array **in-place** — no extra list is created.  
At each step, the last element is popped and inserted at the correct position.

###  Code
```python
def rearrange_array_alternately(array):
    if len(array) < 3:
        return array[::-1]

    pointer = 0
    for idx in range(len(array) // 2):
        value = array.pop(-1)      # Remove last element
        array.insert(pointer, value)  # Insert at alternate position
        pointer += 2
    return array
```

### Time and Space Complexity

---

| Metric | Complexity |
|------|------------|
| Time | O(n²) — insert() shifts elements each time |
| Space | O(1) — in-place rearrangement |

---

## Approach 2: Two-Pointer (Optimized)
This method uses two pointers — one starting from the beginning (left) and another from the end (right).
We alternately take elements from both ends and place them into a new result array.

---

###  Code
```python
def rearrange_alternately(nums):
    result = []
    left, right = 0, len(nums) - 1

    while left <= right:
        if right >= left:
            result.append(nums[right])  # Max element
        if left < right:
            result.append(nums[left])   # Min element
        left += 1
        right -= 1
    return result

```

### Example

---
Input:  [10, 20, 30, 40, 50, 60]
Output: [60, 10, 50, 20, 40, 30]

---

### Time and Space Complexity

---

| Metric | Complexity |
|------|------------|
| Time | O(n) |
| Space | O(n) — due to result array |

---

