# 01 · Arrays & Hashing

## The pattern

Use a hash map or hash set to turn "search the whole array again" into an O(1) lookup. You spend
O(n) memory to drop a nested loop, taking O(n²) down to O(n).

## Reach for it when

- the question is "have I seen this before?" or "how many times does this appear?"
- you need the *partner* of an element (`target - x`), not the element itself
- things must be grouped by some shared signature (sorted letters, letter counts)
- order does not matter, only membership or frequency

## Templates

```python
# 1. Seen-set: detect a repeat / test membership
seen = set()
for x in nums:
    if x in seen:
        ...            # found it
    seen.add(x)

# 2. Value -> index map: find a partner in one pass
index = {}
for i, x in enumerate(nums):
    if target - x in index:
        return [index[target - x], i]
    index[x] = i

# 3. Counting
from collections import Counter
count = Counter(nums)          # value -> occurrences

# 4. Grouping by a signature
from collections import defaultdict
groups = defaultdict(list)
for word in words:
    groups[tuple(sorted(word))].append(word)

# 5. Prefix / suffix accumulation (no hashing, same "precompute to avoid rescans" idea)
prefix = [1] * n
for i in range(1, n):
    prefix[i] = prefix[i - 1] * nums[i - 1]
```

## Problems

| # | Problem | LeetCode | Difficulty | Key idea |
|---|---------|----------|------------|----------|
| 01 | Contains Duplicate | 217 | Easy | seen-set |
| 02 | Valid Anagram | 242 | Easy | compare letter counts |
| 03 | Two Sum | 1 | Easy | value → index map |
| 04 | Group Anagrams | 49 | Medium | group by signature |
| 05 | Top K Frequent Elements | 347 | Medium | count, then bucket by frequency |
| 06 | Encode and Decode Strings | 271 | Medium | length-prefix framing |
| 07 | Product of Array Except Self | 238 | Medium | prefix × suffix products |
| 08 | Longest Consecutive Sequence | 128 | Medium | set + only start at sequence heads |

## Python tools worth knowing cold

- `set`, `dict`, `collections.Counter`, `collections.defaultdict`
- `dict.get(key, default)`, `Counter.most_common(k)`
- tuples are hashable (usable as dict keys); lists are not
