t = tuple(map(int, input().split()))
k = int(input().strip())
n = len(t)
if n == 0:
  t = t
else:
  xoay = n % k
  t = t[xoay:] + t[:xoay]
print(t)