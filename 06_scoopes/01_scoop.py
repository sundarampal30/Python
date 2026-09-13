username = "sundaram"

def function():
    username = "shivank"
    print(username)

print(username)
function()    

# x  = 100
# def function2(y):
#     z = x + y
#     return z

# result = function2(1)
# print(result)

# def function3():
#     global x 
#     x = 20

# function3()
# print(x)


def f1():
    x = 88
    def f2():
        print(x)
    return f2
myresult = f1()
myresult()



def indrajeet (num):
    def actual(x):
        return  x ** num
    return actual

f =  indrajeet(2)
z =  indrajeet(3)

print(f(3))
print(z(3))
