def print_kwargs(**kwargs):
    for key,value in kwargs.items():
        print(f"{key}: {value}")


print_kwargs(name="shaktiman", power="lazer")
print_kwargs(name="sundaram")
print_kwargs(name="arpita", power="lazer", enemy = "Dr.jackaal")        




