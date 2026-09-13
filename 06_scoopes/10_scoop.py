tax_rate = 0.18   # Global variable

def calculate():
    price = 5000    ## Local variable 

    tax = price * tax_rate
    final_price = price + tax 

    print("Price:", price)
    print("Tax:", tax)
    print("Final Price:", final_price)

calculate()