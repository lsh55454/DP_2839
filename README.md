# DP_2839 — 설탕 배달 (Sugar Delivery)

Dynamic-programming solution to [BOJ 2839](https://www.acmicpc.net/problem/2839).

Deliver exactly `N` kg of sugar using 3 kg and 5 kg bags, minimizing the number of bags. Print `-1` if impossible.

## Approach

Top-down memoized recursion:

```
DP(0)        = 0
DP(n < 0)    = INF
DP(1), DP(2) = INF
DP(n)        = min(DP(n-5), DP(n-3)) + 1
```

If the result is `INF` (or larger), the answer is `-1`.

See also the greedy version: [greedy_2839](https://github.com/lsh55454/greedy_2839).

## Run

```bash
echo 18 | python3 main.py   # -> 4
```

## Notes

- **Fails on large inputs:** with the problem limit `N ≤ 5000`, recursion exceeds Python's default limit (1000). Verified: `N = 4999` and `N = 5000` raise `RecursionError`. Fix with `sys.setrecursionlimit(10**4)` or a bottom-up loop.
