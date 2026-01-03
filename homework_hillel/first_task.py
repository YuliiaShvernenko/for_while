for el in lst:
    if el == 0:
        lst.pop(lst.index(el))
        lst.append(el)
        continue
