#Ask th user for marks in math and science . Print pass if marks in both subjects are>=40,else "fail".(and)
science=int(input("Enter marks"))
maths=int(input("Enter marks"))
marks= science+maths
if marks>=40:
    print("pass")
else:
    print("fail")
#2.. A customer gets a discount if the purchase amount is more than 1000 or they have a membership card.Check if the customer gets the discount.(or)
purchase_amount=int(input("Enter amount"))
membership_card=input("Have a membership card(Yes/no)")
if purchase_amount>=1000 or membership_card=="Yes/yes":
    print("customer get discount")
else:
    print("no discount")


#3.take a number and check whether it is divisible by 3.
a=int(input("Enter number"))
if a%3==0:
    print("divible by 3")
else:
    print("not divivble by 3")

#4. Ask the user's age.Print "Teenager" if aage is between 13 and 19.
age=int(input("Enter age"))
if 13<=age<=19:
    print("Teenager")
else:
    print("Adult")

#5. Ask from user, eligible to vote if age>=18,eligible to drive is age>=18 and age <=70.check both using logical operator.
age=int(input("Enter Age "))
if age>=18:
    if age<=70:
        print("Can drive and can vote")
    else:
        print("Can't Drive")
else:
    print("CAnt vote")

#6. A student can sit for thr exam if they have attendence >=75% and have submitted assignments.Take input and check eligibility.
a=int(input("Enter attendence"))
percent=75
assignment=input("Have you submitted your assignments?(yes/no):")
if a>=percent and assignment == "yes":
    print("Student can sit for exam")
else:
    print("Can't sit for exam")

#7. Rewrite leap year condition using logical operators:divible by 4 and not divible by 100,or divible by 400.
year=int(input("enter year "))
if year%4==0 and year%100 !=100 or year%400==0:
        print("Leap year")
else:
    print("not  leap year")

#8. Ask the user for the day(like sunday) and weather it is a holiday(yes/no).print"relax" if it is a sundayor it is a holiday.
day=input("Enter day")
holiday=input("Whether it is holiday(yes/no)?")
if day=="Sunday/sunday"or holiday=="yes":
    print("Relax today is holiday")
else:
    print("go for work")

#9. Check if a number is divisible by 3 and 5both.
num=int(input("Enter num "))
if num%3==0:
    if num%5==0:
        print("num is divible by 3 and 5 both")
    else:
        print("not divisble by 5")
else:
    print("not divible by 3")

#10. Ask for user and password . If username==admin and password=="1234",print"login Successful"otherwise login failed
username="ritika"
lock="54321"
name=input("Enter username: ")
password=input("enter password: ")
if username==name and lock==password:
    print("Login Successful")
else:
    print("login failed")