nums = list(map(int, input().split()))
k = int(input().strip())
pairs = []
n = len(nums)
for i in range(n):
  for j in range(i + 1, n):
    if nums[i] + nums[j] == k:
      pair = (nums[i], nums[j])      
      if pair not in pairs:
        pairs.append(pair)
pairs.sort(key=lambda x: x[0])
print(pairs)
