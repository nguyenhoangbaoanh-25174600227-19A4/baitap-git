n = int(input("Nhập n: "))

for num in range(1, n + 1):
    if num < 2:
        continue

    la_snt = True
    for i in range(2, num):
        if num % i == 0:
            la_snt = False
            break

    if la_snt:
        print(num, end=" ")
        