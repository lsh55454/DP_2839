N = int(input())
result = 0

while N >= 0:
    if N % 5 == 0:    # 1. 5로 나누어떨어지는지 먼저 확인!
        result += (N // 5)
        print(result)
        break
    N -= 3            # 2. 안 나눠지면 3kg 하나 추가
    result += 1
else:
    # while문이 break 없이 종료되었다면 (N < 0이 된 경우)
    print(-1)