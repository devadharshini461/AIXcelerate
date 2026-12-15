str1=input()
if str1==str1[::-1]:
    print("Palindrome")
else:
    print("not a Palindrome")

str1=input()
count=0
for i in str1:
    if i in ['a','e','i','o','u']:
        count=count+1
print(count)

email=input()
i=email.index("@")
print(f"Username:{email[:i]} ,Domain:{email[i+1:]}")

marks = [56, 78, 91, 45, 67, 88, 39, 72]
print(f"Maximum:{max(marks)}\nMinimum:{min(marks)}\nAverage:{(sum(marks)/len(marks)):.2f}")

roll= [105, 101, 103, 101, 108, 105, 110]
roll1=set(roll)
print(roll1)


roll= [105, 101, 103, 101, 108, 105, 110]
odd=[]
even=[]
for i in roll:
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)
print(even,"\n",odd)

dic={"Alice": "1234","Bob": "5678","Charlie": "8765","Diana": "4321"}
name=input()
if name in dic.keys():
    print(f"{name}:{dic[name]}")
else:
    print("Not Found")

str1=input()
words=str1.lower().split()
word_counts = {}
for word in words:
  if word in word_counts:
    word_counts[word] += 1
  else:
    word_counts[word] = 1
for word, count in word_counts.items():
  print(f"{word}: {count}")

a = {"Python", "AI", "Drones", "Robotics"}
b = {"AI", "IoT", "Python", "Design"}
print(a.intersection(b),"\n",a.union(b))

spam= {"win", "free", "prize", "click", "offer", "lottery"}
message = input()
words = message.lower().split()
count = 0
for word in words:
    if word in spam:
        count += 1
if count >= 2:
    print("SPAM")
else:
    print("NOT SPAM")


results = {"Asha": [88, 92, 79],"Ravi": [45, 60, 52],"Kiran": [35, 48, 41],"Meena": [95, 89, 97],"Arun": [70, 66, 58]}
topper = ""
max_total = 0
passed = 0
for name, marks in results.items():
  total = sum(marks)
  avg = total / len(marks)
  if min(marks) >= 50:
    res = "Pass"
    passed = passed + 1
  else:
    res = "Fail"
  if total > max_total:
    max_total = total
    topper = name
  print(name, "- Total:", total, "Average:", round(avg, 2), "Result:", res)
pct = (passed / len(results)) * 100
print("Class Topper:", topper)
print("Pass Percentage:", pct, "%")



