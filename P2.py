n=int(input())
result="Even" if n%2==0 else "Odd"
print(result)

max=0
for i in range(3):
    n=int(input())
    max=n if n>max else max
print(max)
    

unit=int(input())
if unit>100 and unit<200:
    print((unit-100)*2.25)
elif unit>200:
    print((100*2.25)+((unit-200)*4.50))
else:
    print(0)

year=int(input())
if (year%4==0 and year%100!=0) or year%400==0:
    print("Leap Year")
else:
    print("Not a Leap Year")
    

n=int(input())
sum=0
for i in range(1,n+1):
    sum=sum+i
print(sum)

for i in range(1,51):
    if i%3==0 and i%5==0:
        print(i)
        

n=int(input())
fact=1
for i in range(1,n+1):
    fact=fact*i
print(fact)

n=int(input())
count=0
while n>0:
    count=count+1
    n=n//10
print(count)

for i in range(6):
    n=1
    while n<=i:
        print(n,end="")
        n=n+1
    print()

n=int(input())
prime=1
for i in range(2,n):
    if n%i==0:
        print("Not a prime")
        break
    else:
        prime=0
if prime:
    print("prime")
    

import random
secret=random.randint(1,50)
print(secret)
for i in range(7):
    n=int(input())
    if n==secret:
        print("found")
        break
    else:
        continue


import random
secret=random.randint(1,50)
print(secret)
for i in range(7):
    n=int(input())
    if n==secret:
        print("found")
        break
    else:
        continue

