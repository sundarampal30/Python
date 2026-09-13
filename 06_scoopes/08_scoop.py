x =  "Global"

def outer():
    x =  "outer"
    
    def inner():
        x  = "inner"
        print(x)
    inner()
outer()