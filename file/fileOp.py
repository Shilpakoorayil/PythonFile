# Overwriting happens here
# file=open("example.txt","w")
# file.write("Hello this is from python,,,")
# file.close()


# .................................................

# file=open("example.txt","r")
# content=file.read() #read the content
# print(content)
# file.close()

#...................content add.............
#Contents will remain and add new contents

# file=open("example.txt","a")
# file.write("\n This is shilpa")
#.............................................

# with open ("example.txt","r") as file:
#   content =file.read()
#   print(content)
  #no need to call file.close() manually

#...........................................

  #Reading line by line:
# with open("example.txt","r") as file:
#      for line in file:
#          print(line.strip())
#This is efficient for large files
#...................................................


# import os
# #check if file exists
# print(os.path.exists("example.txt"))
# #Rename
# os.rename("example.txt","newfile001.txt")
# #Delete
# os.remove("newfile.txt")

#.....................................

# try:
#     with open("nofile.txt","r") as f:
#         print(f.read())
# except FileNotFoundError:
#     print("The file was not found!")   

#.............................................    
#printy(10/0)  ZERO DIVISION ERROR

#SYNTAX ERROR:

#rUN TIME ERRORS(Exceptions):
#(here we are using try method)
#try:
    #code that might cause error
#except:
    #what to do if an error happens
#.......................................
# try:
#     num=int(input("Enter a number :"))
#     print(10/num)
# except:
#     print("Oops! Something went wrong")    
    #..............................


# try:
#    num=int(input("Enter a number :"))
#    print(10/num)
# except ZeroDivisionError:
#    print("You can't divide by zeroi@") 
# except ValueError:
#    print("please enter a valid number")   
#.........................................
try:
 num=int(input("Enter a number :"))
 print(10/num)
except ZeroDivisionError:
   print("You can't divide by zeroi@") 
except ValueError:
   print("please enter a valid number") 
else:
   print("success")
finally:
   print("Program finishes.")
#................................................
#do error handling problems


