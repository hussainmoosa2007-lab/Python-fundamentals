n = int(input())
m = n
rev = 0
if n<0:
    print("Not a palindrome")
else:
    while n>0:
        k = n%10
        rev = (rev*10)+k
        n = n//10
    if m == rev:
        print("Palindrome")
    else:
        print("Not a palindrome")