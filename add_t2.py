def digit_root(num):
    while num > 9:
        num = sum(int(dig) for dig in str(num))

    return num
