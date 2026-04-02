# a=10
# b=15
# print(a is b)
# print(a is not b)

# name="help4code"
# print("z"in name)
# print("p" in name )

#WAP to accept any one num and check pos, neg and zero
# no= int(input("enter any one number"))
# if no>0:
#     print("positive number")
# if no<0:
#     print("Negative number")
# if no ==0:
#     print("number is zero") 

# a=int(input("enter number"))
# b=int(input("enter number"))
# c=int(input("enter number"))
# d=int(input("enter number"))
# e=int(input("enter number"))

# if a>b and a>c and a>d and a>e :
#     print(a,"is greater")
# if b>a and b>c and b>d and b>e :
#     print(b,"is greater")
# if c>a and c>b and c>d and c>e :
#     print(c,"is greater")
# if d>a and d>b and d>c and d>e :
#     print(d, "is greater")
# if e>a and e>b and e>c and e>d :
#     print(e,"is greater")

# username = input("enter username :")
# password = input("enter password :")
# if username == password:
#     print('Login succesfull')
# else:
#     print("invalid credential")

#wap to accept phy,chem,maths marks calc total and percentage and if percentage is greater then equal to 60 and gender is equal to male so he is eligible for placement else eligible for data entry job

# phy = int(input("enter the marks of phy:"))
# chem = int(input("enter the marks of chem:"))
# maths = int(input("enter the marks of maths:"))
# gender =input("enter gender(male/female)")
# total = phy+chem+maths 
# percentage = total/3.0
# print("total=",total)
# print("percentage=",percentage)

# if percentage >= 60 and gender=="male":
#     print("eligible for placement")
# else:
#     print("not eligible")

#nested if else: #wap to accept value of A,B,C and find max value

# if condition-1:
#     if condition-2:
#         #statement
#     else:
#         #statement
# else:
#     if condition-3:
#              #statement
#     else:
#         #statement        

# p1 = int(input("enter p1:"))
# p2 = int(input("enter p2:"))
# p3 = int(input("enter  p3:"))

# if p1>p2:
#     if p1>p3 :
#         print(p1,"is greater")
#     else:
#         print(p3,"is greater")
# else:
#     if p2>p3:
#         print(p2,"is greater ")
#     else:
#         print(p3,"is greater")

# day= input("enter your day :")

# if day =="saturday" or day == "SATURDAY" or day =="sunday" or day =="SUNDAY":
#     print("weekend")
# else:
#     print("working day")


# char = ord(input("enter any char:"))
# if char >=65 and char<=91:
#      print("it is a character is in uppercase")
# elif char>=97 and char<=122:
#      print("it is a character is in lowercase")
# elif char>=48 and char<=57:
#      print("it is a number")
# else:
#     print("it is a special character")

Amount = int (input("please enter the amount for withdraw:"))
print(" 100 notes= ",Amount//100)
print(" 50 notes= ",(Amount%100)//50)
print(" 50 notes= ",((Amount%100)%50)//20)
print(" 50 notes= ",(((Amount%100)%50)%20)//10)
print(" 50 notes= ",((((Amount%100)%50)%20)%10)//5)

      
