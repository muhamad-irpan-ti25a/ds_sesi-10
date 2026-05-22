res = 0
for i in range (3):
    for j in range (2):
        if i == j:
            continue
        res += i+j
    print(res)