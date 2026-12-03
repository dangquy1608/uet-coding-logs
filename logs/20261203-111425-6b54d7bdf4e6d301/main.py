def Max_Of_Two(a: int, b: int) -> int:
    if a - b > 0:
      return a
    elif a - b == 0:
      return "a = b"
    else:
      return b
    pass


a, b = map(int, input().split())
print(Max_Of_Two(a, b))