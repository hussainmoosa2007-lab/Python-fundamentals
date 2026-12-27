n = int(input("Enter the amount in numbers: "))
k2, k3, k4, k5 = 0, 0, 0, 0

if n<=0 or n%100!=0:
    print("Enter valid amount")

else:
    k2 = n//2000
    n = n%2000
    
    k3 = n//500
    n = n%500
    
    k4 = n//200
    n = n%200

    k5 = n//100
    n = n%100

    print(f"2000:{k2} 500:{k3} 200:{k4} 100:{k5}")
