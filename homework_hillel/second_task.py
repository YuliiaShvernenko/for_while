lst = [1, 2, 3, 4, 5]
if not lst:
    result = 0
else:
    sum = 0
    for i, el in enumerate(lst):
      if i % 2 == 0:
        sum += el
        continue
    result = sum * lst[-1]
print(result)
