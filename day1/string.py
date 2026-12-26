str1 = "Hello, World!"
str2 = "natu is a don.\n he is a good boy."
str3 = "csk will win \t the ipl 2027"
print(str2)
print(str3)
final = str1 + str3


print(final)
print(str2[3:7])
print(str2.capitalize())
#practice
age = input("enter your age:")
print("lenght of my age is ",len(age))
print(str2.count(" "))
if(int(age)>=17):
    print("you are eligible for marriage")
elif("age<=17"):
    print("you are not eligible for marriage")

#CSK
marks =int(input("enter your marks:"))
if(marks>=90):
    print("you got an A grade")
elif(marks>=80):
    print("you got a B grade")
else:
    print("take you time identify your mistakes. \n slove your mistakes.\n  improveit best of luck for next time")

    #next program
num = int(input("enter your number"))
if(num %2 == 0):
    print("number is even")
else:
    print("number is odd")

a = int(input("enter your number"))
b = int(input("enter your number"))
c = int(input("enter your number"))

if(a>b and a>c):
    print("a is greater",a)
elif(b>=c):
    print("b is greater",b)
else:
    print("c is greater",c)