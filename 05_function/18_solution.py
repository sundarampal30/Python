    #   Prime Number Function

def check_prime(number):
    if number <= 1:
     return "Not prime"

    for  i in range(2, number):
     if number % i == 0:
      return "Not prime"

     return  "prime"
result = (check_prime(10))
print(result)    
    
