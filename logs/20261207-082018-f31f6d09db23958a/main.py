nums = list(map(int, input().split()))
dem = {}
for i in nums:
  if i in dem:
    dem[i] += 1
  else:
    dem[i] = 1
nho_nhat = min(dem, key=lambda i: (-dem[i], i))
print(nho_nhat)