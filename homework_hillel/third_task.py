import random
l = random.randint(3, 10)
list_1 = [random.randint(1, 9) for el in range(l)]
list_2 = [list_1[0], list_1[2], list_1[-2]]
