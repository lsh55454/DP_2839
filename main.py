INF = 3000001

def main():
    N = int(input())
    result = 0

    arr = [0 for _ in range(N + 1)]

    result = DP(N, arr)
    if result<=INF: print(result)
    else: print(-1)

def DP(n, arr):
    if n < 0:
        return INF
    elif n == 0:
        return 0
    elif n < 3:
        return INF
    elif arr[n] != 0:
        return arr[n]
    else:
        arr[n] = min(DP(n-5, arr) + 1, DP(n-3, arr) + 1)
        return arr[n]


if __name__ == "__main__":
    main()