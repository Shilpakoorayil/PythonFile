# def greet():
#     print("HELOO,WELCOME TO PYTHON")

# greet()
# greet()
# greet()    
#..................................................
# def greet(name):
#     print(f"HELLO,{name}")

# greet("Anu")
# greet("Ram")    
#.....................................................
#Difference argument and parathesis?
# .................................................

# def add(num1,num2):
#     print(num1+num2)
#     # return num1+num2

# add(2,5)
# add(40,10)
# x=10
# y=60
# add(x,y)
# print(add(x,y))
#......................................................
# def add(num1,num2):
#     return num1+num2
# x=add(3,5)
# print(f"x={x}")
# print(f"sum: {add(10,40)}")
# res=add(6,7)
# print("res:",res)
# print(add(2,6))
#.............................................
# [1] Function to Check Even or Odd

# def check_even_odd(num):
#     if num % 2 == 0:
#         return "Even"
#     else:
#         return "Odd"
    
# print(check_even_odd(12))
# print(check_even_odd(7))
#..............................................
#[2] Reverse a number
# def reverse_number(num):
#     rev = 0
#     while num > 0:
#         rev = rev * 10 + num % 10
#         num = num // 10
#     return rev
# print(reverse_number(1234))   # 4321
#............................................
# 3️ Function to Find Factorial
# def factorial(n):
#     fact = 1
#     for i in range(1, n + 1):
#         fact = fact * i
#     return fact
# print(factorial(5))   # 120
# ......................................
#4 Palindrome /not
# def is_palindrome(num):
#     original = num
#     rev = 0

#     while num > 0:
#         rev = rev * 10 + num % 10
#         num = num // 10

#     if original == rev:
#         return "Palindrome"
#     else:
#         return "Not Palindrome"
# print(is_palindrome(121))
# print(is_palindrome(123))

#.........................................
#5 greatest of three numbers
# def max_of_three(a, b, c):
#     if a >= b and a >= c:
#         return a
#     elif b >= a and b >= c:
#         return b
#     else:
#         return c
    
# print(max_of_three(34,56,78))  
#.............................................
# 🔹 Argument = value
#🔹 Parentheses = brackets to call a function  
###############################
# 🟢 Parameter = variable     #
# 🟢 Argument = value         # 
# 🟢 Parentheses = brackets   #
###############################
#05/01/2026
#function to print numbers 1 to n
# def print_num(n):
#     sum=0
#     for i in range (1,n+1):
#            sum+=i
#     return sum

# total=print_num(5)
# print(f"total ; {total}")  
#...................................  


# def fact(n):

#    factorial=1
#    for i in range (1,n+1):
#           factorial*=i
#         return factorial
   
# factori=fact(5)
    
# print(f"factorial  is {factori}")
#.........................................

#febinoci
# def febi(n):
#      a,b=0,1 #0,1,1,2,3,5
#      i=0
#      while i< n:
#           print(a,end="")
#           a,b=b,a+b
#           i+=1

# num=int(input("Enter n: ")) 
# febi(num)         
      
#DEFAULT PARAMETER      #......................................

# def greet(name="Guest"):
#     print("Hi",name )

# greet()
# greet("Anu")    
#......................................................
#KEY WORD ARGUMENTS

# def student(name,age,is_student=True):
#     print("Name:",name,"Age:",age, "is_student",is_student)



# student(is_tudent=False,age=20,name='Anu')
#...........................................................
#variable number of argument
#Arguments are storing like a tuple of arguments

# def total(*numbers):
#     sum=0
#     for n in numbers:
#         sum+=n
#     return sum
# print(total(2,4,6))
# print(total(2,4)) 
# print(total(2,4,3,4,5,6,6,7,7))   
#..........................................................
# * variable length arguments :  passing as single dictatory
# def show_student(*stdents):
#     for i,student in enumerate(stdents,start=1):
#         print(f"\nStudent {i}:")
#         for key,value in student.items():
#             print(key,":",value)
# show_student(
#       {"name":"SAHILA","age":20,"grade":"A"},
#        {"name":"SAILA","age":20,"grade":"A"},
#         {"name":"SILA","age":20,"grade":"A"}
#   )          
  #......................................................
  # **kwargs :key value pairs
def info(**details):
    for k,v in details.items():
        print(f"{k}:{v}")

info(name="SHIL",age=20,city="Kozhikode")        
#........................................................
#call both

def  student_details(*arg,**kwargs):
    print("Extra Info: ",arg)
    print("Student Details:")
    for key,value in kwargs.items():
        print(key,":",value)

student_details("Batch B1","Python Full stacker", name="Rahul",age=22,grade="B",city="Delhi")  
#.................................................................................................
def generate_bill(**items):
    print("Customer Bill") 
    print("...................")
    total=0
    for item,price in items.items():
        print(f"{item} : ${price}")
        total+=price     
    print("................")
    print(f"Total Ampount = ${total}")

generate_bill(apple=50,milk=30,bread=40,rice=200)        
generate_bill(prange=50,milk=30,bread=40,rice=200) 
generate_bill(pinapple=50,milk=30,bread=40,rice=200) 
generate_bill(mango=50,milk=30,bread=40,rice=200) 
#......................................................................................................................
#String  Functions: 
#casefold,swapcase,calpitalize
# repr: for denotting space exactly what it was
#strip : Remove space
#.......................................................................................................................
# Create a string variable and store some text in it
s = "Python String and variable"
# Converts all letters in the string to lowercase
print("Lowercase:", s.lower())       
# Converts all letters in the string to uppercase
print("Uppercase:", s.upper())        
# Converts the first letter of each word to uppercase
print("Title Case:", s.title())      
# Converts only the first letter of the string to uppercase, rest to lowercase
print("Capitalize:", s.capitalize()) 
# Swaps the case of each letter (uppercase becomes lowercase and vice versa)
print("Swapcase:", s.swapcase())     
# Similar to lower(), but more powerful for case-insensitive comparisons (used for languages with special characters)
print("Casefold:", s.casefold())
#...................................................................
# Create a string with extra spaces at the beginning and end
s = "   Hello Python   "
# Print the original string using repr() to clearly show spaces
print("Original:", repr(s))          
# Removes spaces from both the beginning and the end of the string
print("strip():", repr(s.strip()))   
# Removes spaces only from the left side (beginning) of the string
print("lstrip():", repr(s.lstrip()))  
# Removes spaces only from the right side (end) of the string
print("rstrip():", repr(s.rstrip()))
#...............................................................
# Replace Substring:
# s="Hello World Helo World"
# print("Orginal",s)
# print("Replace 'World with 'python: ",s.replace("World","Python"))
# print(s)
# #......................................
#split
# s="banana,mango,ornge"
# print("orginal:",s)
# print("split by commas:",s.split(","))
# words=["python","is","Programming","languag"]
# print("John with space: "," ".join(words))
#.................................................................
#rfind/index
# path="/home/user/deskyop/file.txt"
# lslash=path.rfind("/")
# filename=path[lslash+1:]
# print(filename)
#...................................

s="HELLO WORLD"
print("Find 'O' :",s.find("O"))
print("RFind 'O' :",s.rfind("O"))
print("index 'W' :", s.index("W"))
#..............................................
#cOUNT OCCURANCE

s="banana"
print("count 'a':" ,s.count("a"))
#..........................................
#START/END

s="Python"
print("start with :",s.startswith("Py"))
print("end with :",s.endswith("on"))
#..............................................
#Check type of charaters
# Create string variables
s1 = "Hello"
s2 = "123"
s3 = "Hello123"
s4 = "   "  # String containing only spaces
# Check if all characters in s1 are alphabet letters
print("s1.isalpha():", s1.isalpha())   
# Check if all characters in s2 are digits
print("s2.isdigit():", s2.isdigit())   
# Check if all characters in s3 are alphanumeric (letters or numbers)
print("s3.isalnum():", s3.isalnum())  
# Check if s4 contains only whitespace
print("s4.isspace():", s4.isspace())   
# Check if s1 follows title case (first letter uppercase, rest lowercase)
print("s1.istitle():", s1.istitle())   
# Check if all letters in s1 are uppercase
print("s1.isupper():", s1.isupper())  
# Check if all letters in s1 are lowercase
print("s1.islower():", s1.islower())
#.....................................................

#zfill : show digits in alignment by adding zeros
#create a string variable first
s="42"
s2="567"
print("zfill(s):",s.zfill(5))#brackets shows how many length should be add on

#print(width,fillchar)
s = "Hello"

print("center:", s.center(20, '@'))
print("ljust :", s.ljust(20, '-'))
print("rjust :", s.rjust(20, '-'))

#.................................................
# Sample data: student ID, name, and marks
students = [
    {"id": 1, "name": "Alice", "marks": 85},
    {"id": 23, "name": "Bob", "marks": 92},
    {"id": 7, "name": "Charlie", "marks": 78},
    {"id": 15, "name": "Diana", "marks": 100}
]
def get_marks(student):
    return student['marks']
# Sort students by marks (descending)   
students_sorted=sorted(students,reverse=True,key=get_marks)
title="Student Report Card"
print("\n"+ title.center(40,"="))
print("ID".center(6),"Name".ljust(15),"Marks".rjust(5))
print("-"*40)
for student in students_sorted:
    student_id = str(student['id']).zfill(3)
    name=student['name'].ljust(15)
    marks=str(student['marks']).rjust(5)
    print(student_id.center(6),name,marks)
print("="*40)
#................................
#PARTITION

y="HELLO-WORKD-PYTHON-LANG"
print("partition by '-':", y.partition("-"))
print("partition by '-':",y.rpartition("-"))
#...................................
#encode
#........................................



