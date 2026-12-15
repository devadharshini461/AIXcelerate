name="Devadharshini S"
age=18
cgpa=9.2
print(f"I am {name},age {age},CGPA {cgpa}")

print(type(2026),type(98.5),type("2026"),type(False),type(3>2))

mark1=int(input())
mark2=int(input())
mark3=int(input())
total=mark1+mark2+mark3
avg=total/3
print(f"Total:{total} ,Avg:{avg:.2f}")

cel=float(input())
fah=cel*(9/5)+32
print(f"{fah:.2f}")

leng=int(input())
bre=int(input())
print(f"Area:{leng*bre},Perimeter:{2*(leng+bre)}")

n=int(input())
hour=n//60
min=n%60
print(f"{hour} hours and {min} minutes.")

a=15
b=40
a,b=b,a
print(a,b)

p=int(input())
r=int(input())
t=int(input())
si=(p*r*t)/100
print(p+si)

attend=int(input())
marks=int(input())
eligible=attend>=75 and marks>=20
print(eligible)

crt=int(input())
num=int(input())
print(f"{(crt/num)*100:.1f} %")

num=int(input())
cost=float(input())
dinner=int(input())
print(f"Food cost:{num*cost}\nSpecial Dinner:{dinner*60}\nGrand Total:{(num*cost+dinner*60)*0.05+(num*cost+dinner*60)}")



