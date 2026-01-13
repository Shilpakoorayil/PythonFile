# student={"name":"shilpa", "age":30, "grade" :"A"}
# for i in student:
#     print(i,student[i]) 

# #...............................................
# for key,value in student.items():
#     print(value)  
#     #............................................
#     # for key,value in student.items():
#     print(key,value)   
 #............................................
# #reverse
# word=input("please enter word") 
# rev=''
# for char in word:
#         rev=char+rev
#         print(f"reverse :{rev}")
 #............................................ #palindrome
word=input("please enter word : ") 
rev=''
for char in word:
        rev=char+rev
print(f"reverse :{rev}")   

if word==rev: #word[::-1]
        print(f"{word} is a palindrome")
else:
        print(f"{word} is not a palindrome")   
 #.....................................................            