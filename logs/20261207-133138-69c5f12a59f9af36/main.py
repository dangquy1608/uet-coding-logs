def swap(x, y) -> int:
  x, y = y, x
x, y = map(int, input().split())
print(swap(x, y))