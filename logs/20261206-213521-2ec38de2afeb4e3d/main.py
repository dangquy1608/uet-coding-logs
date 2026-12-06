số = list(map(int, input().split()))
sum = []
tong = 0
for i in số:
  tong += i
  sum.append(tong)
print(sum)