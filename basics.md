# Python LeetCode Refresher — Page 1: Basics

Patterns and syntax you'll reach for on easy/medium problems. Copy, adapt, solve.

See also: [graphs-dp-intervals.md](./graphs-dp-intervals.md)

---

## Lists

```python
# Create
arr = [0] * n                    # [0, 0, 0, ...]
arr = list(range(n))             # [0, 1, 2, ...]
arr = [i * 2 for i in range(n)]  # list comprehension

# Common ops
arr.append(x)          # add to end — O(1)
arr.pop()              # remove last — O(1)
arr.pop(i)             # remove at index — O(n)
arr.insert(i, x)       # insert at i — O(n)
arr.extend(other)      # append all from other list

len(arr)
arr[i], arr[-1], arr[i:j]   # slice [i, j)

arr.sort()                          # in-place
sorted(arr)                         # new list
arr.sort(key=lambda x: x[1])        # sort by 2nd element
arr.sort(key=lambda x: (-x[0], x[1]))  # custom multi-key

# Search / count
x in arr                            # O(n)
arr.index(x)                        # first index, raises if missing
arr.count(x)

# Reverse / copy
arr.reverse()                       # in-place
rev = arr[::-1]
copy = arr[:]                       # shallow copy
```

---

## 2D Arrays (Grids)

```python
rows, cols = m, n

# m rows, n cols — all 0s
grid = [[0] * cols for _ in range(rows)]

# WRONG for mutable inner lists:
# grid = [[0] * cols] * rows   # all rows share same list!

# With initial value
grid = [[False] * cols for _ in range(rows)]
grid = [[-1] * cols for _ in range(rows)]

# Access / iterate
grid[r][c]
for r in range(rows):
    for c in range(cols):
        grid[r][c] += 1

for row in grid:           # iterate rows
    for val in row:
        pass

# Neighbors (4-direction)
DIRS4 = [(0, 1), (0, -1), (1, 0), (-1, 0)]
for dr, dc in DIRS4:
    nr, nc = r + dr, c + dc
    if 0 <= nr < rows and 0 <= nc < cols:
        ...

# 8-direction (including diagonals)
DIRS8 = [(0,1),(0,-1),(1,0),(-1,0),(1,1),(1,-1),(-1,1),(-1,-1)]
```

---

## Loops & Comprehensions

```python
# Range
for i in range(n):           # 0 .. n-1
for i in range(start, end):  # start .. end-1
for i in range(n, 0, -1):    # reverse

# Enumerate (index + value)
for i, val in enumerate(arr):
    pass

# Zip two lists
for a, b in zip(list1, list2):
    pass

# Dict / set iteration
for k in d:                  # keys
for k, v in d.items():
for x in s:

# List comprehensions
squares = [x * x for x in arr]
evens = [x for x in arr if x % 2 == 0]
flat  = [x for row in matrix for x in row]   # flatten 2D

# Dict comprehension
count_map = {x: arr.count(x) for x in set(arr)}  # slow; use Counter instead
```

---

## Dicts

```python
d = {}
d = dict()

d[key] = val
val = d.get(key, default)      # safe read, no KeyError
if key in d:
    ...

d.keys(), d.values(), d.items()
del d[key]

# Frequency counting
freq = {}
for x in arr:
    freq[x] = freq.get(x, 0) + 1

# defaultdict — auto default on missing key
from collections import defaultdict
freq = defaultdict(int)
freq[x] += 1

graph = defaultdict(list)      # adjacency list
graph[u].append(v)

# Counter
from collections import Counter
cnt = Counter(arr)             # {elem: count}
cnt.most_common(k)             # k most frequent [(elem, count), ...]
cnt[x] += 1
```

---

## Sets

```python
s = set()
s = set(arr)

s.add(x)
s.remove(x)        # KeyError if missing
s.discard(x)       # no error if missing

x in s             # O(1) average
len(s)

# Set ops
a | b   # union
a & b   # intersection
a - b   # difference

# Dedupe while keeping order (Py 3.7+)
seen = set()
unique = []
for x in arr:
    if x not in seen:
        seen.add(x)
        unique.append(x)
```

---

## Stack, Queue, Deque

```python
from collections import deque

# Stack — use list
stack = []
stack.append(x)
top = stack.pop()

# Queue — use deque (list.pop(0) is O(n))
q = deque()
q.append(x)
front = q.popleft()

# Deque — both ends O(1)
dq = deque([1, 2, 3])
dq.appendleft(x)
dq.popleft()
```

---

## Heap (Priority Queue)

```python
import heapq

heap = []                      # min-heap
heapq.heappush(heap, val)
smallest = heapq.heappop(heap)
heap[0]                        # peek min

# Max-heap trick: store negatives
heapq.heappush(heap, -val)
max_val = -heapq.heappop(heap)

# Heapify existing list — O(n)
heapq.heapify(arr)

# Push/pop in one line
heapq.heappushpop(heap, val)
heapq.heappush(heap, (priority, item))   # tuple compares lexicographically
```

---

## BFS (Graph / Grid)

```python
from collections import deque

def bfs(start):
    q = deque([start])
    visited = {start}
    while q:
        node = q.popleft()
        for nei in graph[node]:
            if nei not in visited:
                visited.add(nei)
                q.append(nei)

# Grid BFS — shortest path in unweighted grid
def bfs_grid(grid, sr, sc):
    rows, cols = len(grid), len(grid[0])
    q = deque([(sr, sc, 0)])   # (row, col, distance)
    visited = {(sr, sc)}

    while q:
        r, c, dist = q.popleft()
        if (r, c) == target:
            return dist
        for dr, dc in DIRS4:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited:
                if grid[nr][nc] != obstacle:
                    visited.add((nr, nc))
                    q.append((nr, nc, dist + 1))
    return -1
```

---

## DFS (Graph / Grid)

```python
# Recursive DFS on graph
def dfs(node, visited):
    visited.add(node)
    for nei in graph[node]:
        if nei not in visited:
            dfs(nei, visited)

# Iterative DFS — stack
def dfs_iter(start):
    stack = [start]
    visited = {start}
    while stack:
        node = stack.pop()
        for nei in graph[node]:
            if nei not in visited:
                visited.add(nei)
                stack.append(nei)

# Grid DFS (mutate grid to mark visited, or use visited set)
def dfs_grid(r, c):
    if r < 0 or r >= rows or c < 0 or c >= cols:
        return
    if grid[r][c] == 0:          # already visited / blocked
        return
    grid[r][c] = 0               # mark visited
    for dr, dc in DIRS4:
        dfs_grid(r + dr, c + dc)
```

---

## Trees

```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# DFS — recursive
def inorder(node):    # left, root, right
    if not node:
        return
    inorder(node.left)
    # process node.val
    inorder(node.right)

def preorder(node):   # root, left, right
    if not node:
        return
    # process node.val
    preorder(node.left)
    preorder(node.right)

def postorder(node):  # left, right, root
    if not node:
        return
    postorder(node.left)
    postorder(node.right)
    # process node.val

# BFS / level-order
def level_order(root):
    if not root:
        return []
    q = deque([root])
    result = []
    while q:
        level = []
        for _ in range(len(q)):
            node = q.popleft()
            level.append(node.val)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        result.append(level)
    return result

# Build from list (LeetCode style: null = None)
def build_tree(values):
    if not values:
        return None
    root = TreeNode(values[0])
    q = deque([root])
    i = 1
    while q and i < len(values):
        node = q.popleft()
        if values[i] is not None:
            node.left = TreeNode(values[i])
            q.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            q.append(node.right)
        i += 1
    return root
```

---

## Linked Lists

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# Traverse
cur = head
while cur:
    # process cur.val
    cur = cur.next

# Dummy head — simplifies insert/delete at head
dummy = ListNode(0, head)
# ... do work ...
return dummy.next
```

---

## Binary Search

```python
# Find index where condition becomes true (template)
def bisect_left(arr, target):
    lo, hi = 0, len(arr)
    while lo < hi:
        mid = (lo + hi) // 2
        if arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo   # first index where arr[i] >= target

# Built-in
import bisect
bisect.bisect_left(arr, x)    # insert position (left)
bisect.bisect_right(arr, x)   # insert position (right)
bisect.insort(arr, x)         # insert keeping sorted
```

---

## Two Pointers / Sliding Window

```python
# Two pointers — sorted array
lo, hi = 0, len(arr) - 1
while lo < hi:
    s = arr[lo] + arr[hi]
    if s == target:
        ...
    elif s < target:
        lo += 1
    else:
        hi -= 1

# Sliding window — variable size
left = 0
for right in range(len(s)):
    # expand: add s[right] to window
    while window_invalid:
        # shrink: remove s[left]
        left += 1
    # update answer with window [left, right]
```

---

## Strings

```python
s = "hello"
s[i], s[i:j], s[::-1]
"".join(chars)                  # list of chars → string
list(s)                         # string → list of chars

s.isalpha(), s.isdigit(), s.isalnum()
s.lower(), s.upper()
ord('a'), chr(97)               # 97
# a-z: ord(c) - ord('a')

from collections import Counter
Counter(s)                      # char frequencies
```

---

## Useful Math & Bit Tricks

```python
# Div / mod
n // 2, n % 2
divmod(n, d)                    # (quotient, remainder)

# Min / max
min(arr), max(arr)
float('inf'), float('-inf')

# Swap
a, b = b, a

# Bits
n & 1          # odd?
n >> 1         # // 2
n << 1         # * 2
n & (n - 1)    # clear lowest set bit

# GCD / LCM
import math
math.gcd(a, b)
lcm = a * b // math.gcd(a, b)
```

---

## itertools (Handy on Medium)

```python
from itertools import permutations, combinations, product

list(permutations([1, 2, 3]))           # all orderings
list(combinations([1, 2, 3], 2))        # (1,2), (1,3), (2,3)
list(product([0, 1], repeat=3))         # cartesian product

# Group consecutive
from itertools import groupby
for key, group in groupby(sorted(arr)):
    ...
```

---

## Quick Pattern → Tool Map

| Problem vibe | Reach for |
|---|---|
| Shortest path, level-by-level | BFS + `deque` |
| Explore all paths / islands | DFS (recurse or stack) |
| Top K / running min-max | `heapq` |
| Count / group | `Counter`, `defaultdict` |
| Duplicate check | `set` |
| Sorted + find pair | Two pointers or binary search |
| Subarray/substring with constraint | Sliding window |
| Tree level order | BFS on tree |
| Tree in-order property | DFS inorder |
| Merge intervals / scheduling | Sort by start/end |

---

## LeetCode Boilerplate

```python
class Solution:
    def solve(self, nums: list[int]) -> int:
        ...
```

```python
# Local test
if __name__ == "__main__":
    sol = Solution()
    print(sol.solve([1, 2, 3]))
```

---

## Common Gotchas

```python
# Shallow copy of 2D — use comprehension, not * rows
grid = [[0] * n for _ in range(m)]

# Default arg mutable trap
def f(x, seen=None):
    if seen is None:
        seen = set()

# Mod for negative indices in circular arrays
idx = (i + n) % n

# Sort tuples: (primary asc, secondary desc)
arr.sort(key=lambda x: (x[0], -x[1]))
```
