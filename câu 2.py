m = int(input("Nhập m: "))
n = int(input("Nhập n: "))
if m < n:
    m, n = n, m
while m != n:
    r = m - n
    m = n
    n = r

    if m < n:
        m, n = n, m

print("UCLN là:", m)