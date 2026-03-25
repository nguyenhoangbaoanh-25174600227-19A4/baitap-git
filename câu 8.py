for n in range(1, 1001):
    if n < 2:
        continue

    la_snt = True
    for i in range(2, n):
        if n % i == 0:
            la_snt = False
            break

    if la_snt:
        print(n, end=" ")