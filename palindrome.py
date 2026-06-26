
def palindrome(n,digit):
    
    if n==0:
        return digit
    rem=n%10
    digit=digit*10+rem
    return palindrome(n//10,digit)

print(palindrome(123,0))





