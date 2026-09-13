#    Palindrome Function

def palindrome(value):
    value = str(value)

    if value == value[::-1]:
        return palindrome
    else:
        return("Not palindrome")

result = palindrome(321)
print("palindeome:", result)