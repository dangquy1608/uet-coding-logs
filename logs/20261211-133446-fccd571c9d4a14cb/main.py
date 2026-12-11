a, b = map(int, input().split())
if b <= 1:
  print("0")
else:
  tong = 0
  for i in range(a, b + 1):
    if i < 2:
      continue
    for j in range(2, int(i ** 0.5) + 1):
      if i % j == 0:
        break
    else:
      tong += i
  print(tong)
  