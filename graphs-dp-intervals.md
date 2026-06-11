# Python LeetCode Refresher — Page 2: Graphs, DP & Intervals

Snippet-only patterns for medium problems. See [basics.md](./basics.md) for lists, BFS/DFS basics, trees, etc.

---

## Graph Representation

```python
from collections import defaultdict

# Adjacency list (most common)
graph = defaultdict(list)
for u, v in edges:
    graph[u].append(v)
    graph[v].append(u)       # undirected; skip for directed

# Weighted graph
graph = defaultdict(list)
for u, v, w in edges:
    graph[u].append((v, w))

# Matrix / grid as graph — cell (r,c) is a node
rows, cols = len(grid), len(grid[0])
node_id = r * cols + c       # flatten 2D → 1D if needed
```

---

## Graph Building Patterns

```python
# Edge list → adjacency list
n = num_nodes
graph = [[] for _ in range(n)]
for u, v in edges:
    graph[u].append(v)

# Implicit graph — neighbors generated on the fly
def neighbors(node):
    for option in options:
        yield transform(node, option)

# In-degree (for topological sort / "can finish?")
indeg = [0] * n
for u, v in edges:
    indeg[v] += 1
```

---

## Topological Sort (Kahn's — BFS)

```python
from collections import deque

def topo_sort(n, graph):
    indeg = [0] * n
    for u in range(n):
        for v in graph[u]:
            indeg[v] += 1

    q = deque([i for i in range(n) if indeg[i] == 0])
    order = []

    while q:
        u = q.popleft()
        order.append(u)
        for v in graph[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)

    return order if len(order) == n else []   # [] = cycle exists
```

---

## Dijkstra (Weighted Shortest Path)

```python
import heapq

def dijkstra(n, graph, src):
    dist = [float('inf')] * n
    dist[src] = 0
    heap = [(0, src)]   # (distance, node)

    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue
        for v, w in graph[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(heap, (nd, v))

    return dist
```

---

## Union-Find (Disjoint Set)

```python
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]  # path compression
            x = self.parent[x]
        return x

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        return True

# Usage: cycle detection, connected components, Kruskal-style
uf = UnionFind(n)
for u, v in edges:
    if not uf.union(u, v):
        ...  # already connected
```

---

## BFS/DFS Graph Extras

```python
# Track path / parent for reconstruction
parent = {start: None}
while q:
    u = q.popleft()
    for v in graph[u]:
        if v not in parent:
            parent[v] = u
            q.append(v)

# Reconstruct path from start to target
path = []
cur = target
while cur is not None:
    path.append(cur)
    cur = parent[cur]
path.reverse()

# Count connected components (undirected)
def count_components(n, graph):
    visited = set()
    def dfs(u):
        visited.add(u)
        for v in graph[u]:
            if v not in visited:
                dfs(v)
    count = 0
    for i in range(n):
        if i not in visited:
            dfs(i)
            count += 1
    return count

# Detect cycle in undirected graph (DFS)
def has_cycle(u, par, visited):
    visited.add(u)
    for v in graph[u]:
        if v not in visited:
            if has_cycle(v, u, visited):
                return True
        elif v != par:
            return True
    return False
```

---

## Backtracking Template

```python
def backtrack(path, ...):
    if base_case:
        result.append(path[:])   # copy!
        return

    for choice in choices:
        if not valid(choice):
            continue
        path.append(choice)      # choose
        backtrack(path, ...)
        path.pop()               # unchoose

result = []
backtrack([], ...)
```

```python
# Subsets / combinations — skip duplicates after sorting
nums.sort()
def dfs(start, path):
    result.append(path[:])
    for i in range(start, len(nums)):
        if i > start and nums[i] == nums[i - 1]:
            continue
        path.append(nums[i])
        dfs(i + 1, path)
        path.pop()
```

```python
# Permutations
def permute(path, remaining):
    if not remaining:
        result.append(path[:])
        return
    for i in range(len(remaining)):
        permute(path + [remaining[i]], remaining[:i] + remaining[i+1:])
```

---

## Dynamic Programming — Core Idea

```python
# 1D DP array
dp = [0] * (n + 1)
dp[0] = base
for i in range(1, n + 1):
    dp[i] = transition(dp, i)

# 2D DP table
dp = [[0] * (cols + 1) for _ in range(rows + 1)]
for i in range(1, rows + 1):
    for j in range(1, cols + 1):
        dp[i][j] = ...

# Space optimization — rolling array (only need previous row)
prev = [0] * (n + 1)
curr = [0] * (n + 1)
for i in range(...):
    for j in range(...):
        curr[j] = ...
    prev, curr = curr, prev
```

---

## Classic 1D DP Patterns

```python
# Fibonacci-style
dp = [0, 1] + [0] * (n - 1)
for i in range(2, n + 1):
    dp[i] = dp[i - 1] + dp[i - 2]

# House robber — include/exclude
# dp[i] = max(dp[i-1], dp[i-2] + nums[i])
prev2, prev1 = 0, 0
for x in nums:
    prev2, prev1 = prev1, max(prev1, prev2 + x)

# Coin change — min coins for amount
INF = float('inf')
dp = [INF] * (amount + 1)
dp[0] = 0
for a in range(1, amount + 1):
    for c in coins:
        if c <= a:
            dp[a] = min(dp[a], dp[a - c] + 1)

# LIS — O(n log n) with patience sorting / bisect
import bisect
tails = []
for x in nums:
    i = bisect.bisect_left(tails, x)
    if i == len(tails):
        tails.append(x)
    else:
        tails[i] = x
lis_len = len(tails)
```

---

## Classic 2D DP Patterns

```python
# Unique paths on grid
dp = [[1] * cols for _ in range(rows)]
for r in range(1, rows):
    for c in range(1, cols):
        dp[r][c] = dp[r - 1][c] + dp[r][c - 1]

# 0/1 Knapsack
# dp[w] = max value with capacity w
dp = [0] * (capacity + 1)
for weight, value in items:
    for w in range(capacity, weight - 1, -1):   # reverse! avoid reuse
        dp[w] = max(dp[w], dp[w - weight] + value)

# LCS — longest common subsequence
dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
for i in range(1, len(a) + 1):
    for j in range(1, len(b) + 1):
        if a[i - 1] == b[j - 1]:
            dp[i][j] = dp[i - 1][j - 1] + 1
        else:
            dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

# Edit distance
for i in range(1, m + 1):
    for j in range(1, n + 1):
        if a[i-1] == b[j-1]:
            dp[i][j] = dp[i-1][j-1]
        else:
            dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])
```

---

## DP on Strings / Subarrays

```python
# Palindrome — expand around center
def expand(l, r):
    while l >= 0 and r < len(s) and s[l] == s[r]:
        l -= 1
        r += 1
    return s[l + 1:r]

# Palindrome DP table
is_pal = [[False] * n for _ in range(n)]
for i in range(n - 1, -1, -1):
    for j in range(i, n):
        if s[i] == s[j] and (j - i <= 2 or is_pal[i + 1][j - 1]):
            is_pal[i][j] = True

# Kadane — max subarray sum
best = cur = nums[0]
for x in nums[1:]:
    cur = max(x, cur + x)
    best = max(best, cur)

# Prefix sum for range queries
prefix = [0]
for x in nums:
    prefix.append(prefix[-1] + x)
# sum(nums[i:j]) = prefix[j] - prefix[i]
```

---

## Memoization Template

```python
from functools import lru_cache

@lru_cache(maxsize=None)
def dp(i, j):
    if base:
        return ...
    return ...

# Manual memo (mutable args / lists)
memo = {}
def dfs(state):
    if state in memo:
        return memo[state]
    ...
    memo[state] = result
    return result
```

---

## Intervals — Sort & Sweep

```python
# Always sort first — usually by start
intervals.sort(key=lambda x: x[0])

# Merge overlapping intervals
merged = []
for start, end in intervals:
    if not merged or start > merged[-1][1]:
        merged.append([start, end])
    else:
        merged[-1][1] = max(merged[-1][1], end)

# Insert interval
def insert(intervals, new):
    res = []
    s, e = new
    for a, b in intervals:
        if b < s:
            res.append([a, b])
        elif a > e:
            res.append([s, e])
            s, e = a, b
        else:
            s = min(s, a)
            e = max(e, b)
    res.append([s, e])
    return res

# Check overlap
def overlaps(a, b):
    return a[0] <= b[1] and b[0] <= a[1]

# Meeting rooms — sort by end time for greedy scheduling
intervals.sort(key=lambda x: x[1])
```

---

## Intervals on a Line (Sweep)

```python
# Convert to events: +1 at start, -1 at end
events = []
for s, e in intervals:
    events.append((s, 1))
    events.append((e, -1))
events.sort()

count = 0
max_overlap = 0
for _, delta in events:
    count += delta
    max_overlap = max(max_overlap, count)
```

---

## Binary Search on Answer

```python
# When answer is monotonic: if x works, x+1 works (or vice versa)
def feasible(x):
    ...

lo, hi = min_answer, max_answer
while lo < hi:
    mid = (lo + hi) // 2
    if feasible(mid):
        hi = mid          # search lower (minimize)
    else:
        lo = mid + 1
answer = lo
```

---

## Monotonic Stack

```python
# Next greater element
stack = []   # indices
result = [-1] * len(nums)
for i, x in enumerate(nums):
    while stack and nums[stack[-1]] < x:
        j = stack.pop()
        result[j] = x
    stack.append(i)

# Daily temperatures — same pattern
# Histogram / largest rectangle — stack of increasing heights
```

---

## Trie (Prefix Tree)

```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.end = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for c in word:
            node = node.children.setdefault(c, TrieNode())
        node.end = True

    def search(self, word):
        node = self.root
        for c in word:
            if c not in node.children:
                return False
            node = node.children[c]
        return node.end

    def starts_with(self, prefix):
        node = self.root
        for c in prefix:
            if c not in node.children:
                return False
            node = node.children[c]
        return True
```

---

## Pattern → Tool Map (Page 2)

| Problem vibe | Reach for |
|---|---|
| Course schedule, build order | Topological sort |
| Shortest path (weighted, non-negative) | Dijkstra + heap |
| Connected components, redundant edge | Union-Find |
| All combinations / permutations | Backtracking |
| Optimal substructure, overlapping subproblems | DP + memo |
| Max/min subarray | Kadane or prefix sum |
| Overlapping ranges, meetings | Sort intervals + merge/sweep |
| "Minimum maximum" / "maximum minimum" | Binary search on answer |
| Next greater/smaller element | Monotonic stack |
| Prefix lookups on strings | Trie |
