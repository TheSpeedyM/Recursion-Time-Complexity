def prints(n):
    if n <= 0:
        return
    print("My cat is white")
    prints(n // 2)
    prints(n // 2)


prints(9999)