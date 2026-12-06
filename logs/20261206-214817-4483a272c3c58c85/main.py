num = list(map(int, input().split()))
dem = {'positives': 0, 'negatives': 0, 'zeros': 0}
for i in num:
  if i < 0:
    dem{'negatives'} += 1
  elif i > 0:
    dem{'positives'} += 1
  else:
    dem{'zeros'} += 1
print(dem)