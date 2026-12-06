num = list(map(int(), input().split()))
result = []
for x in nums:
  if x not in result:
    result.append(x)
print(result)