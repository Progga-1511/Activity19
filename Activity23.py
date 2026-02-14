def func(a,b):
    return(a+b)
sum=func(5,5)
print(sum)

for i in range(9):
    if i==3:
        continue
    print(i)

for i in range(9):
    if i==4:
        break
    print(i)

a= input("Enter a word: ").lower()
for i in a:
    if (i =='a'):
        print("A is found.")
        break
    else:
        print("A is not found.")

for x in range(10):
    if x % 20 == 0:
        print("Twist")
    elif x % 15 == 0:
        pass
    elif x % 5 == 0:
        print("Fizz")
    elif x % 3 == 0:
        print("Buzz")
    else:
        print(x)

var = 10
while var >0:
    var = var - 1
    if var == 5:
        continue
    print("\nCurrent variable value: ", var)
print("\nGood bye!")

def find_due(due, total):
    if total==0:
        print("Enter a valid amount.")
    else:
        remaining_amount=total-due
        return remaining_amount
total_amount=int(input("Total amount: "))
due_amount=int(input("Due amount: "))
result=find_due(due_amount, total_amount)
print("Remaining amount: ", result)

def check_result(marks):
    for num in marks:
        if num<0:
            pass
        if num==0:
            continue
        if num>100:
            break
        if num>=60:
            return "Passed"
    return "No student passed"
student_marks=[0,35,20,75,110]
result=check_result(student_marks)
print(result)
