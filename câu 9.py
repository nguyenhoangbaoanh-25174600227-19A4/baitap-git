while True:
    user = input("Nhập ID: ")
    pw = input("Nhập password: ")

    if user == "admin" and pw == "123":
        print("Đăng nhập thành công")
        break
    else:
        print("Sai, nhập lại")