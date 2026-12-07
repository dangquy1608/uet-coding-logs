t = tuple(map(int, input().split()))
k = int(input())
n = len(t)
if n > 0:
  xoay = n % k
  t = t[xoay:] + t[:xoay]
print(t)