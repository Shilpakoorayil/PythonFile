# i=1
# while i<=5:
#  print(i)
#  i+=1
# #  intentation

# print("done")

#print number 5 to 1

# i=5
# while i>=1:
#  print(i)
#  i-=1

#print even numbers b/w 1 to 10
# i=2
# while i<=10:
#    print(i)
#    i=i+2
#we should give semicolon while starting a block
#........................................................

#Factorial pf a number 5!=5*4*3*2*1
# i=1
# fact=1
# while i<=5:
#     fact*=i
#     i+=1
# print(f"factorial 5 is {fact}")
#.......................................
# n=int(input("enter a number : "))   
# i=1
# fact=1
# while i<=n:
#     fact*=i
#     i+=1
# print(fact)
#.........................................
#guess a number

# secret =7
# guess =0
# while True:
#      guess=int(input("enter your guess: "))
#      if guess==secret:
#           print("Congratulation my dear")
#           break
#      else:
#           print("Please try again")
#////////////////////////////////////////////////
#loop throught array
# arr=[10,33,44,66,77]
# i=0
# while i<len(arr):
#     print(arr[i])
#     i+=1

#.....................................
#for loop
#start,stop,step
#step: How much to increase each time
# for i in range(6): #0-5
#     print(i)

# for i in range(0 ,10): #1-5
#     print(i)

# for i in range(1,10,2): #2,4,6,8
#     print(i)
#............................................

#sum of nubere 1 to 100
# n1=int(input("enter a number : "))
# sum=0
# for i in range(1,n1+1):
#     sum+=i
    
# print(f"sum is {sum}")
#//...........................................
# num = int(input("Enter a number: "))
# rev = 0

# while num > 0:
#     digit = num % 10
#     rev = rev * 10 + digit
#     num = num // 10

# print("Reversed Number:", rev)
#.............................................
# 01/01/2026
#.............................................
#print Array:
# list1=[10,20,30,40]

# for i in list1:
#     print(i)
##..............for taking index...................

# for index,value in enumerate(list1):
#     print(index,value)
#.............................................

# str1="HELLO"
# for char in str1:
#     print(char)
#............................
# fruits=["APPLE","BANANA","ORANGE"]
# for index, fruit in enumerate(fruits,start=1):
#       print(index,fruit)
 # .................................

#sum numbers in alist
# marks=[30,50,29,40]
# total_mark=0
# for mark in marks:
#     total_mark+=mark
# print(f"total mark={total_mark}")

#............................
#largest number in the list
# marks=[30,59,32,60]
# largest=marks[0]
# for mark in marks:
#     if mark>largest:
#         largest=mark

# print(f"largets : {largest}")
#......................................
#smallest number
# marks=[30,59,32,60]
# smallest=marks[0]
# for mark in marks:
#     if mark<smallest:
#         smallest=mark

# print(f"SMALLEST : {smallest}")
# #...........................

#FIND SECOND LARGEST NUMBER
#...........................

#....NESTED FORLOOP............................
for i in range(4):
    for j in range(i+1):
      print("* " ,end="")
    print()  
 #.........................................

n=5
for i in range (1,n+1):
     for j in range(i):
      print(j+1,end="")
     print()        
 #....................................    
