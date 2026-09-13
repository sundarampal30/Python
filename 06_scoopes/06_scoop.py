def outer():
    x = 20

    def inner():
        print("Enter the valur:", x)

    inner()
outer()