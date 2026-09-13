def outer():
    x = 30

    def inner():
        nonlocal x
        # x =  50

    inner()
    print("Enter the value:", x)
outer()