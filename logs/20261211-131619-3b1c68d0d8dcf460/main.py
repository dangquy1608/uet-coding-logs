a, b, c = map(int, input().split())
if (a <= 0) or (b <= 0) or (c <= 0) or (a + b <= c) or ( b + c <= a) or (c + a <= b):
  print("Khong phai tam giac")
elif (a > 0) and (b > 0) and (c > 0) and (a + b > c) and ( b + c > a) and (c + a > b):
  print("Tam giac thuong")
elif (a == b) or (c == a) or (c == b):
  print("Tam giac can")
else:
  print("Tam giac deu")