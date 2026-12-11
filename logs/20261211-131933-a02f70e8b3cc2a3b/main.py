a, b, c = map(int, input().split())
if (a > 0) and (b > 0) and (c > 0) and (a + b > c) and ( b + c > a) and (c + a > b) and (a == b == c):
  print("Tam giac deu")
elif (a > 0) and (b > 0) and (c > 0) and (a + b > c) and ( b + c > a) and (c + a > b) and ((a == b) or (b == c) or (c == a)):
  print("Tam giac can")
elif (a > 0) and (b > 0) and (c > 0) and (a + b > c) and ( b + c > a) and (c + a > b):
  print("Tam giac thuong")
else:
  print("Khong phai tam giac")