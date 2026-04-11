# print('prasahantjha777'.isalnum())
# print('prashantjha'.isalpha())
# print('777f'.isdigit())
# print('sdsdsdsd'.islower())
# print(''.islower())
# print('PRASHANTj'.isupper())
# print('My Name Is Prashant '.istitle())
# print(''.istitle())
# print(''.isspace())
# print("Hello".startswith("He"))
# print("Hello".endswith("lo"))

# print("Prashant".find("z"))
# print("Prashant".index("r"))
# print("Prashant jha".count("a"))

#check if a key exists in a dictionary
# my_dict = {"name": "Prashant", "age": 30,}
# key_to_check = "age"
# if key_to_check in my_dict:
#     print(f"Key '{key_to_check}' exists in the dictionary.")
# else:
#     print(f"Key '{key_to_check}' does not exist in the dictionary.")

#count frequency of elements in a list using a dictionary
# my_list = [1,2,2,3,4,3,5]
# frequency_dict = {}
# for item in my_list:
#     if item in frequency_dict:
#         frequency_dict[item] += 1
#     else:
#         frequency_dict[item] = 1
# print(frequency_dict)

#EXCEPTION HANDLING

# n1 = int(input("Enter first value: "))
# n2 = int(input("Enter second value: "))
# try:
#     print(n1/n2)
# except:
#     print("can't devide by zero")
# print("To be continued")

# try:
#     n1 = int(input("Enter first value: "))
#     n2 = int(input("Enter second value: "))
#     print(n1/n2)
# except ZeroDivisionError:
#     print("can't devide by zero")
# except ValueError:
#     print("Please enter a valid integer")

#     print("To be continued")

# try:
#     n1 = int(input("Enter first integer number: "))
#     n2 = int(input("Enter second integer number : "))
#     print(a/b)
# except(ValueError, ZeroDivisionError) as message:
#         print(message)


# try:
#     n1 = int(input("Enter the first number: "))
#     n2 = int(input("Enter the second number: "))
#     result = n1 / n2
    
# except(ZeroDivisionError, ValueError) as e:
#     print("Enter correct no:", e)
# except:
#     print("this is default except block")

# try:
#     a=int(input("Enter first integer number: "))
#     b=int(input("Enter second integer number : "))
#     print(a/b)
# except(ZeroDivisionError, ValueError) as message:
#     print("Enter correct no:", message)
# else:
#     print("every thing is ok")

# try:
#     n1 = int(input("Enter the first number: "))
#     n2 = int(input("Enter the second number: "))
#     result = n1 / n2
    
# except(ZeroDivisionError, ValueError) as e:
#     print("Enter correct no:", e)
# finally:
#     print(" i will always execute")

# try:
#     a=int(input("Enter first number: "))
#     b=int(input("Enter second number : "))
#     try:
#         print(a/b)
#     except ZeroDivisionError as msg:
#         print(msg)
# except ValueError as msg:
#     print(msg)

# try:
#     a=int(input("enter first integer no :"))
#     b=int(input("enter second integer no:"))
#     print(a/b)
# except (ValueError,ZeroDivisionError) as message :
#     print(message)
# else:
#     print("there is no error in try block")
# finally:
#     print("I am finally block i akways whether exception")

#the replaced digit in the data are 7,8 and 3 so,the security code is 3
# data = [5,7,8,3,7,8,9,2,3]
# n = 0
# for i in range(len(data)):
#     for j in range(i + 1, len(data)):
#         if data[i] == data[j]:
#             n += 1

# print(n)

# mylist = [5,7,8,3,7,8,9,2,3]
# newlist = []

# for i in range(len(mylist)):
#     count = 0
#     key = mylist[i]

#     j=i+1
#     while j<len(mylist):
#         if key == mylist[j]:
#             newlist.append(key)
#         j = j+1
# print(len(newlist)

#find the second largest element
# list = [7,3,9,2,8]
# list.sort()
# print(list)
# print(list[-2])

# i=1
# while i<=5:
#     print(i)
#     i= i+1

# username =""
# password =""
# while username !="admin" and password !="admin":
#     username = input("enter username:")
#     passord = input("enter password:")

# name = 'programming'
# vowels=['a','e','i','o','u']
# cons=0
# vowel=0
# for i in name:
#     if i in vowels:
#         pass
#     else:
#         cons+=1

# name = "programming"
# vowel=['a','e','i','o','u']
# cons=0
# vow=0
# for i in name:
#     if i in vowel:
#         vow+= 1
#     else:
#         cons += 1
# print(vow,":vowels",cons,":consolent")


#write a function to remove all occurences of a given element from a list
# def remove_occurrences(lst, element):
#     return [item for item in lst if item != element]
# my_list = [1, 2, 3, 4, 2]
# element_to_remove = 2

# result = remove_occurrences(my_list, element_to_remove)
# print(result)

# loigic : use a loop to iterate through the list and accoumulate the product 
# input : [2,3,4,5]
# output : 120
# list = [2,3,4,5]
# product = 1
# for i in list:
#     product = product*i
# print(product)


# f = open("myfile.txt","w")
# print("name of file:",f.name)
# print("file mode   :",f.mode)
# print("readable: ", f.readable())
# print("writable: ", f.writable())
# print("file.closed: ", f.closed)
# f.close()
# print("file.closed: ", f.closed)

# f = open("myfile.txt", "a")
# f.write("\n pune is a smart city")
# f.close()
# print("file opration is done")

# f = open("myfile.txt", "w")
# mylist =["prashant","mahesh","suresh"]
# mytuple =("prashant","mahesh","suresh")

# f.writelines(mylist)
# f.writelines(mytuple)

# f.close()
# print("written work has done succesfully")
# print("file opration is done")

# f = open("myfile.txt","r")
# print(f.read())
# f.close()

# with open("myfile.txt","w") as f:
#     f.write("amit\n")
#     f.write("shish\n")
#     f.write("uttam\n")
#     print("file closed:",f.closed)
# print("file closed:",f.closed)

# with open("myfile.txt","r")as f:
#     content = f.read()
#     print(content)

# f1=open("nissan gtr.jpg","rb")
# f2=open("car.jpg","wb")
# data=f1.read()
# f2.write(data)
# print("new image is available with the name:")

# import csv 
# f=open("student.csv","a",newline="")
# a=csv.writer(f)
# # a.writerow(["studentID","rollno","name","mobileno"])

# studentid =int(input("enter student id:"))
# rollno= int(input("enter your roll number:"))
# name= input("enter your name:")
# mobileno= int(input("enter your mobile no:"))
# a.writerow([studentid,rollno,name,mobileno])
# print("student record has been saved")



import csv
f = open("student.csv", "a", newline = "")
a = csv.writer(f)
a.writerow(["studentID","rollno","name","mobileno","email","marks1","marks2","marks3","total","percentage","result"])
studentid = int(input("enter the studentID:"))
rollno = int(input("enter the rollno:"))
name = input("enter the name:")
mobileno = int(input("enter the mobileno:"))
email = input("enter the email:")
marks1 = int(input("enter the marks1:"))
marks2 = int(input("enter the marks2:"))
marks3 = int(input("enter the marks3:"))
percentage = (marks1+marks2+marks3)/3
if percentage >= 40:
    result = "pass"
else:
    result = "fail"
    
a.writerow([studentid,rollno,name,mobileno,email,marks1,marks2,marks3,marks1+marks2+marks3,percentage,result])
print("student record has save")
