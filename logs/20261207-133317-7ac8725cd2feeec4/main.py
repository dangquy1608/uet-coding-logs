def swap(x, y) -> int:
  return y, x
x, y = map(int, input().split())
x, y = swap(x, y)
print(swap(x, y))