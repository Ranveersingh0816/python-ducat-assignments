# 1. Take a number from the user and check whether it is positive or negative.
number=int(input("enter your number:"))
if(number>=0):
    print("number i positive")
else:
    print("number is negative")

# 2. Take a number and check whether it is even or odd.
number=int(input("enter your number"))
if(number%2==0):
    print("number is even")
else:
    print("number is odd")

# 3. Take a number and check whether it is greater than 10 or not.
number=int(input("enter your number:"))
if(number>10):
    print("your number is greater than 10")
else:
    print("your number is less than 10")
# 4. Take age as input and check whether the person is eligible to vote.
age=int(input("enter your age:"))
if(age>=18):
    print("you are eligible")
else:
    print("you are not eligible")

# 5. Take marks as input and check whether the student passed or failed (passing
# marks = 40).
marks=int(input("enter your marks:"))
if(marks>=40):
    print("pass")
else:
    print("you are fail")

# 6. Take two numbers and print which one is greater.
num1=int(input("enter your num1:"))
num2=int(input("enter your num2:""))
if(num1>num2):
    print("num1 is greater")
else:
    print("num2 is greater")

# 7. Take a number and check whether it is divisible by 5.
number=int(input("enter your number:"))
if(number%5==0):
    print("your number is divisible by 5")
else:
    print("your number is not divisible by 5")
   
# 8. Take a number and check whether it is zero or not.
number=int(input("enter your number:"))
if(number==0):
    print("number is zero")
else:
    print("number is not zero")
            
# 9. Take three numbers and find the largest among them.
num1=int(input("enter your number1:"))
num2=int(input("enter your number2:"))
num3=int(input("enter your number3:"))
if(num1>num2) and (num1>num3):
   print("num1 is greater")
elif(num2>num1) and (num2>num3):
     print("number2 is greater")
else:
      print("num3 is greater")


# 10. Take a year as input and check whether it is a leap year.
year=int(input("enter your number:"))
if(year%400==0):
    print("its a leap year")
else:
    print("it not a leap year")
# 11. Take marks and assign grade:
#  90 and above → A
#  75 to 89 → B
#  50 to 74 → C
#  Below 50 → Fail
marks=int(input("enter your number:"))
if(marks>=90):
    print("A") 
elif(marks>=75 and marks<=89):
    print("B")
elif(marks>=50 and marks<=74):
    print("C")
elif(marks<50):
    print("fail")

# 12. Take a character as input and check whether it is a vowel or consonant.
 char=str(input("enter your character:"))
if(char=="a"or char=="e"or char=="i"or char=="o"or char=="u"):
  print("char is vowel")
else:
 print("char is consonant")

# 13. Take two numbers and find the smallest among them.
num1=int(input("enter your number1:"))
num2=int(input("enter your number2:"))
if(num1<num2):
   print("number1  is the smallest")
else:
   print("number2 is smallest")

# 14. Take a number and check whether it is a multiple of both 3 and 7.
number=int(input("enter your number"))
if(number%3==0 and number%7==0)
    print("number is multiple of 3 and 7 both")
else:
    print("number is not multiple of both")

# 15. Create a simple calculator:

# . Take two numbers and an operator (+, -, *, /)
# . Perform operation based on user input.

num1=int(input("enter your number:"))
num2=int(input("enter your numner2:"))
operator=input("enter your operator(+,-,*,/):")
if(operator=="+"):
  print(num1+num2)
elif(operator=="-"):
  print(num1-num2)
elif(operator=="*"):
  print(num1*num2)
elif(operator=="/"):
  print(num1/num2)
else:
  print("invalid opreator")