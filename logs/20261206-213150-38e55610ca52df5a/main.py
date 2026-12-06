num = list(map(int, input().split()))
result = []
for x in num:
  if x not in result:
    result.append(x)
print(result)