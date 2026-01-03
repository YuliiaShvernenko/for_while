if not lst:
    result = 0
else:
    last_el = lst[-1]
    for el in lst:
      if lst.index(el) % 2 != 0:
        lst.remove(el)
        continue
    result = sum(lst) * last_el

