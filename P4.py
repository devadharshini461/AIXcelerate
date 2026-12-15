import math
def circle_area(r):
    area = math.pi * r * r
    return area
print(f"{circle_area(7):.2f}")

def large(a,b,c):
    if a>b and a>c:
        return a
    elif b>a and b>c:
        return b
    else:
        return c
print(large(12,45,30))
    

def convert(cgpa,factor=10):
    return cgpa*factor
print(convert(8.6))
print(convert(8.6,9.5))
    

def vowels(text):
    count=0
    for i in text:
        if i.lower() in ['a','e','i','o','u']:
            count=count+1
    return count
print(vowels("python"))

def lis(num):
    return min(num),max(num),sum(num)/len(num)
print(lis([23, 45, 12, 67, 34, 89]))

import random
count=0
for i in range(10):
    r1=random.randint(1,7)
    r2=random.randint(1,7)
    print(r1,r2)
    if r1==r2:
        count=count+1
print(count)

with open("todo.txt","w") as f:
    f.write("Vision Board\n")
    f.write("Cleaning\n")
    f.write("Shopping\n")
with open("todo.txt","a") as d:
    d.write("Cooking\n")
with open("todo.txt", "r") as f:
    tasks = f.readlines()
for i in range(len(tasks)):
    print(i + 1, tasks[i].strip())

def get_number(prompt):
    while True:
        try:
            n=float(input(prompt))
            return n
        except ValueError:
            print("Invalid input. Enter a number.")
n1 = get_number("Enter first number: ")
n2 = get_number("Enter second number: ")
print(n1+n2)

try:
    n1 = float(input())
    n2 = float(input())
    result = n1 / n2
    print("Result:", result)
except ValueError:
    print("Invalid input. Please enter numbers only.")
except ZeroDivisionError:
    print("Cannot divide by zero.")

def accuracy(actual,predicted):
    count=0
    for i in range(len(actual)):
        if actual[i]==predicted[i]:
            count=count+1
    result =(count/len(actual))*100
    return result
actual = ["rock", "paper", "scissors", "rock", "paper"]
predicted = ["rock", "paper", "rock", "rock", "scissors"]
print("Accuracy:", accuracy(actual, predicted))

questions = {
    "What is the capital of India?": "New Delhi",
    "Which language is used for web development?": "HTML",
    "What is 5 + 5?": "10",
    "Which planet is known as the Red Planet?": "Mars",
    "What is the full form of CPU?": "Central Processing Unit"
}
def ask(question,answer):
    user=input(question+"\n")
    if user.lower()==answer.lower():
        print("correct")
        return True
    else:
        print("Wrong")
        return False
name=input()
score=0
for question,answer in questions.items():
    if ask(question,answer):
        score=score+1
print("Score",score)
if score==5:
    print("Excellent")
elif score>=3:
    print("Good")
else:
    print("keep Practicsing")
with open("scores.txt", "a") as f:
    f.write(name + " - " + str(score) + "/5\n")
print("Score saved successfully!")
    







